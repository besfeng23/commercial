#!/usr/bin/env python3
"""Mission 04 Studio-Grade Technical & Frame-by-Frame QC Inspector for Controlled Test 01.

Target file: pipeline/03-ai-generated-footage/0B_fork-split_veo-3.1_v01.mp4
Preserves original generated output byte-for-byte, writes .meta.json provenance sidecar,
extracts full-resolution inspection frames + 12-tile contact sheet + temporal frame-diff
stability metrics + YUV exposure/highlight/color-continuity telemetry against Beat 1 v10.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
GEN_DIR = REPO_ROOT / "pipeline" / "03-ai-generated-footage"
TARGET_MP4 = GEN_DIR / "0B_fork-split_veo-3.1_v01.mp4"
META_JSON = GEN_DIR / "0B_fork-split_veo-3.1_v01.meta.json"
CS_DIR = REPO_ROOT / "pipeline" / "04-contact-sheets"
QC_FRAMES_DIR = REPO_ROOT / "pipeline" / "10-qc-evidence" / "extracted-frames" / "test01_0B_fork_v01"

REF_2455_SHA256 = "75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9"
REF_1798_SHA256 = "f1d059a14099d55cd74d55659039ccade9ac86972180d1cc12467ca9bbe9cc18"

# Finished Beat 1 v10 storm colorimetry benchmark (from mission03_finishing_metrics.json)
BENCHMARK_BEAT1 = {"YAVG": 58.63, "UAVG": 139.06, "VAVG": 119.49, "SATAVG": 14.61}

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
if not os.path.exists(FONT):
    FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Mission 04 studio QC on 0B_fork-split_veo-3.1_v01.mp4")
    parser.add_argument("--file", type=Path, default=TARGET_MP4, help="Path to 0B_fork-split_veo-3.1_v01.mp4")
    parser.add_argument("--credit-cost", type=str, default="UNRECORDED", help="Actual displayed Flow credit cost")
    parser.add_argument("--remaining-credits", type=str, default="UNRECORDED", help="Remaining Flow credit balance")
    parser.add_argument("--generated-at", type=str, default="", help="Actual generation UTC timestamp")
    args = parser.parse_args()

    clip_path = args.file.resolve()
    if not clip_path.is_file():
        print(f"BLOCKED: Expected generated clip not found at {clip_path}", file=sys.stderr)
        return 1

    raw = clip_path.read_bytes()
    video_sha256 = hashlib.sha256(raw).hexdigest()
    blob_sha = subprocess.check_output(
        ["git", "hash-object", "--no-filters", str(clip_path)], cwd=REPO_ROOT
    ).decode().strip()

    probe = json.loads(subprocess.check_output([
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", str(clip_path)
    ]).decode())
    vs = next((s for s in probe.get("streams", []) if s.get("codec_type") == "video"), {})
    fc = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
        "-show_entries", "stream=nb_read_frames", "-of", "json", str(clip_path)
    ]).decode())
    nb_frames = int(fc.get("streams", [{}])[0].get("nb_read_frames", 0) or 0)
    dur = float(probe.get("format", {}).get("duration", 0.0))

    # Measure per-frame signalstats (YAVG, YMIN, YMAX, UAVG, VAVG, SATAVG, YDIF temporal delta)
    p_stats = subprocess.run([
        "ffmpeg", "-i", str(clip_path),
        "-vf", "format=yuv420p,signalstats=stat=tout+vrep+brng,metadata=print:file=-",
        "-f", "null", "/dev/null"
    ], capture_output=True, text=True)

    keys = ("YAVG", "YMIN", "YMAX", "UAVG", "VAVG", "SATAVG", "YDIF", "TOUT")
    series = {k: [] for k in keys}
    for line in p_stats.stdout.splitlines():
        for k in keys:
            tag = f"lavfi.signalstats.{k}="
            if tag in line:
                series[k].append(float(line.split(tag)[-1].strip()))

    telemetry = {
        "YAVG_mean": round(sum(series["YAVG"]) / len(series["YAVG"]), 2) if series["YAVG"] else None,
        "YMIN_lowest": round(min(series["YMIN"]), 2) if series["YMIN"] else None,
        "YMAX_highest": round(max(series["YMAX"]), 2) if series["YMAX"] else None,
        "UAVG_mean": round(sum(series["UAVG"]) / len(series["UAVG"]), 2) if series["UAVG"] else None,
        "VAVG_mean": round(sum(series["VAVG"]) / len(series["VAVG"]), 2) if series["VAVG"] else None,
        "SATAVG_mean": round(sum(series["SATAVG"]) / len(series["SATAVG"]), 2) if series["SATAVG"] else None,
        "YDIF_mean": round(sum(series["YDIF"]) / len(series["YDIF"]), 2) if series["YDIF"] else None,
        "YDIF_max_spike": round(max(series["YDIF"]), 2) if series["YDIF"] else None,
        "TOUT_outlier_max": round(max(series["TOUT"]), 4) if series["TOUT"] else None,
        "delta_vs_beat1_benchmark": {
            "dYAVG": round((sum(series["YAVG"]) / len(series["YAVG"])) - BENCHMARK_BEAT1["YAVG"], 2) if series["YAVG"] else None,
            "dUAVG": round((sum(series["UAVG"]) / len(series["UAVG"])) - BENCHMARK_BEAT1["UAVG"], 2) if series["UAVG"] else None,
            "dVAVG": round((sum(series["VAVG"]) / len(series["VAVG"])) - BENCHMARK_BEAT1["VAVG"], 2) if series["VAVG"] else None,
        },
    }

    # Extract 12-tile contact sheet and 0.25s (every 6 frames) full-res inspection frames
    CS_DIR.mkdir(parents=True, exist_ok=True)
    QC_FRAMES_DIR.mkdir(parents=True, exist_ok=True)
    step = max(dur / 12.0, 0.1)
    cs_out = CS_DIR / "cs_0B_fork-split_veo-3.1_v01.jpg"
    subprocess.run([
        "ffmpeg", "-y", "-i", str(clip_path),
        "-vf", (
            f"fps=1/{step:.4f},scale=480:-2,"
            f"drawtext=fontfile='{FONT}':text='%{{pts\\:hms}} (sample %{{n}})':x=8:y=8:"
            f"fontsize=18:fontcolor=white:box=1:boxcolor=black@0.75:boxborderw=4,"
            "tile=4x3:padding=6:margin=6:color=0x111111"
        ),
        "-frames:v", "1", "-q:v", "2", str(cs_out)
    ], check=True, capture_output=True)

    subprocess.run([
        "ffmpeg", "-y", "-i", str(clip_path),
        "-vf", "select='not(mod(n\\,6))'", "-vsync", "vfr", "-q:v", "2",
        str(QC_FRAMES_DIR / "frame_step6_%03d.jpg")
    ], check=True, capture_output=True)

    meta = {
        "production_id": "CUTA-0B-FORK",
        "beat": "0B",
        "timeline_frames": "192-263 (72 frames = 3.0000s @ 24fps)",
        "test_version": "v01",
        "filename": clip_path.name,
        "size_bytes": len(raw),
        "video_sha256": video_sha256,
        "git_blob_sha_unfiltered": blob_sha,
        "generated_at_utc": args.generated_at or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "model": "Veo 3.1",
        "workflow": "Ingredients to Video",
        "configured_aspect_ratio": "16:9",
        "configured_outputs": 1,
        "actual_credit_cost": args.credit_cost,
        "remaining_credit_balance": args.remaining_credits,
        "export_resolution": f"{vs.get('width')}x{vs.get('height')}",
        "codec": vs.get("codec_name"),
        "pix_fmt": vs.get("pix_fmt"),
        "r_frame_rate": vs.get("r_frame_rate"),
        "avg_frame_rate": vs.get("avg_frame_rate"),
        "duration_sec": dur,
        "exact_frame_count": nb_frames,
        "source_references": [
            {"filename": "2455.png", "sha256": REF_2455_SHA256},
            {"filename": "1798467263955.jpg", "sha256": REF_1798_SHA256},
        ],
        "signal_telemetry": telemetry,
        "contact_sheet": str(cs_out.relative_to(REPO_ROOT)),
        "extracted_frames_dir": str(QC_FRAMES_DIR.relative_to(REPO_ROOT)),
        "qc_verdict": "PENDING_VISUAL_PLAYBACK_SIGN_OFF",
    }
    META_JSON.write_text(json.dumps(meta, indent=2) + "\n")
    print(json.dumps(meta, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
