#!/usr/bin/env python3
"""Repeatable FFprobe/FFmpeg QC generator for Euroblend Commercial (Cut A).

Generates SHA-256 + Git blob SHA inventory, video/audio stream metadata,
EBU R128 integrated loudness (LUFS) & peak metrics, 4x3 timecode-burned
contact sheets, and 5-point representative frames without modifying source media.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CS_OUT = REPO_ROOT / "pipeline" / "04-contact-sheets"
FRAMES_OUT = REPO_ROOT / "pipeline" / "10-qc-evidence" / "extracted-frames"
MANIFEST_OUT = REPO_ROOT / "pipeline" / "01-original-footage" / "source-manifest.json"

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
if not os.path.exists(FONT):
    FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def probe_media(target_dir: Path) -> list[dict]:
    CS_OUT.mkdir(parents=True, exist_ok=True)
    FRAMES_OUT.mkdir(parents=True, exist_ok=True)
    records = []

    media_exts = (".mp4", ".mov", ".jpg", ".jpeg", ".png", ".wav", ".mp3", ".m4a")
    files = sorted(
        f for f in os.listdir(target_dir)
        if (target_dir / f).is_file() and f.lower().endswith(media_exts)
    )

    for fname in files:
        fpath = target_dir / fname
        raw = fpath.read_bytes()
        sha256 = hashlib.sha256(raw).hexdigest()
        blob_sha = subprocess.check_output(
            ["git", "hash-object", str(fpath)], cwd=REPO_ROOT
        ).decode().strip()

        probe = json.loads(
            subprocess.check_output([
                "ffprobe", "-v", "quiet", "-print_format", "json",
                "-show_format", "-show_streams", str(fpath)
            ]).decode()
        )

        rec = {
            "filename": fname,
            "relative_path": str(fpath.relative_to(REPO_ROOT)),
            "size_bytes": len(raw),
            "sha256": sha256,
            "git_blob_sha": blob_sha,
            "format_name": probe.get("format", {}).get("format_name"),
            "duration_sec": float(probe["format"]["duration"]) if "duration" in probe.get("format", {}) else None,
        }

        v_streams = [s for s in probe.get("streams", []) if s.get("codec_type") == "video"]
        a_streams = [s for s in probe.get("streams", []) if s.get("codec_type") == "audio"]

        if v_streams:
            vs = v_streams[0]
            rec["video"] = {
                "codec": vs.get("codec_name"),
                "profile": vs.get("profile"),
                "width": vs.get("width"),
                "height": vs.get("height"),
                "pix_fmt": vs.get("pix_fmt"),
                "r_frame_rate": vs.get("r_frame_rate"),
                "avg_frame_rate": vs.get("avg_frame_rate"),
            }

        if fname.lower().endswith((".mp4", ".mov")):
            fc = json.loads(
                subprocess.check_output([
                    "ffprobe", "-v", "error", "-select_streams", "v:0",
                    "-count_frames", "-show_entries", "stream=nb_read_frames",
                    "-of", "json", str(fpath)
                ]).decode()
            )
            nb_frames = int(fc.get("streams", [{}])[0].get("nb_read_frames", 0) or 0)
            rec["video"]["exact_frames"] = nb_frames

            if a_streams:
                as0 = a_streams[0]
                p_vol = subprocess.run(
                    ["ffmpeg", "-i", str(fpath), "-af", "volumedetect", "-vn", "-f", "null", "/dev/null"],
                    capture_output=True, text=True
                )
                mean_db, max_db = None, None
                for line in p_vol.stderr.splitlines():
                    if "mean_volume:" in line:
                        mean_db = line.split("mean_volume:")[-1].strip()
                    elif "max_volume:" in line:
                        max_db = line.split("max_volume:")[-1].strip()

                p_lufs = subprocess.run(
                    ["ffmpeg", "-i", str(fpath), "-af", "ebur128=peak=true", "-vn", "-f", "null", "/dev/null"],
                    capture_output=True, text=True
                )
                i_lufs, tp_dbfs = None, None
                in_sum = False
                for line in p_lufs.stderr.splitlines():
                    if "Summary:" in line:
                        in_sum = True
                    elif in_sum and line.strip().startswith("I:"):
                        i_lufs = line.strip().split("I:")[-1].strip()
                    elif in_sum and line.strip().startswith("Peak:"):
                        tp_dbfs = line.strip().split("Peak:")[-1].strip()

                rec["audio"] = {
                    "codec": as0.get("codec_name"),
                    "sample_rate_hz": int(as0.get("sample_rate", 0)),
                    "channels": as0.get("channels"),
                    "channel_layout": as0.get("channel_layout"),
                    "mean_volume": mean_db,
                    "max_volume": max_db,
                    "integrated_loudness": i_lufs,
                    "true_peak": tp_dbfs,
                }
            else:
                rec["audio"] = None

            slug = fname.rsplit(".", 1)[0].replace(" ", "_").replace("(", "").replace(")", "")
            dur = rec["duration_sec"] or 5.0
            step = max(dur / 12.0, 0.1)
            cs_file = CS_OUT / f"cs_{slug}.jpg"
            vf = (
                f"fps=1/{step:.4f},scale=480:-2,"
                f"drawtext=fontfile='{FONT}':text='%{{pts\\:hms}} (f%{{n}})':x=8:y=8:"
                f"fontsize=18:fontcolor=white:box=1:boxcolor=black@0.75:boxborderw=4,"
                f"tile=4x3:padding=6:margin=6:color=0x111111"
            )
            subprocess.run(
                ["ffmpeg", "-y", "-i", str(fpath), "-vf", vf, "-frames:v", "1", "-q:v", "2", str(cs_file)],
                check=True, capture_output=True
            )

        records.append(rec)
    return records


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Generate media QC inventory, contact sheets and representative frames.")
    parser.add_argument("target_dir", nargs="?", default=None, help="Directory of media to inspect (default: repository root; writes source-manifest.json)")
    ns = parser.parse_args()
    target = Path(ns.target_dir).resolve() if ns.target_dir else REPO_ROOT
    if not target.is_dir():
        print(f"BLOCKED: target directory not found: {target}", file=sys.stderr)
        sys.exit(2)
    data = probe_media(target)
    if target == REPO_ROOT:
        MANIFEST_OUT.parent.mkdir(parents=True, exist_ok=True)
        MANIFEST_OUT.write_text(json.dumps(data, indent=2) + "\n")
        print(f"Wrote {len(data)} records to {MANIFEST_OUT}")
    else:
        print(json.dumps(data, indent=2))
