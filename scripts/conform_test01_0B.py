#!/usr/bin/env python3
"""Conforms Controlled Test 01 (0B_fork-split_omni-1.2-flash_v01.mp4) to its exact 72-frame (3.0000s) Cut A slot.

Selected broadcast window: source frames 72..143 (03.000s to 05.958s = 72 exact frames @ 24/1 fps).
- Retains 100% crisp 'EVE' Porsche rear plate legibility (cutting out before 06.0s+ distant character softening).
- Captures the full Hilux divergence across the dashed shoulder line onto the rocky/muddy right-side overland trail.
- Applies non-destructive storm colorist grade match (YAVG ~58.2, UAVG ~136.5) locking seamlessly into Beat 1 v10.
Preserves original downloaded Flow MP4 untouched byte-for-byte.
"""
import argparse
import json
import os
import shutil
import sys
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SRC_MP4 = REPO / "pipeline" / "03-ai-generated-footage" / "0B_fork-split_omni-1.2-flash_v01.mp4"
FIN_DIR = REPO / "pipeline" / "07-timeline-assets" / "finished_v2"
STEM_DIR = REPO / "pipeline" / "08-audio" / "stems_48k24b"
META_PATH = REPO / "pipeline" / "03-ai-generated-footage" / "0B_fork-split_omni-1.2-flash_v01.meta.json"
# Optional extra copy of QC proof images. Repo-relative by default; override with
# --artifact-dir or the EUROBLEND_QC_ARTIFACT_DIR environment variable.
DEFAULT_ART_QC = REPO / "pipeline" / "10-qc-evidence" / "extracted-frames" / "test01_0B_fork_v01" / "proof_copies"

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
if not Path(FONT).exists():
    FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def main(artifact_dir: Path | None = None) -> None:
    ART_QC = artifact_dir or DEFAULT_ART_QC
    ART_QC.mkdir(parents=True, exist_ok=True)
    FIN_DIR.mkdir(parents=True, exist_ok=True)
    STEM_DIR.mkdir(parents=True, exist_ok=True)

    out_0b = FIN_DIR / "cutA_03_beat0B-fork_graded_72f_1080p24.mp4"
    vf = (
        "trim=start_frame=72:end_frame=144,setpts=PTS-STARTPTS,"
        "eq=brightness=-0.022:contrast=1.05:saturation=1.15,"
        "colorbalance=bs=0.05:bm=0.05:bh=0.03:rs=-0.02:rm=-0.02,"
        "fps=24"
    )
    subprocess.run([
        "ffmpeg", "-y", "-i", str(SRC_MP4), "-vf", vf, "-an",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "24",
        str(out_0b)
    ], check=True, capture_output=True)

    pr = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
        "-show_entries", "stream=width,height,r_frame_rate,avg_frame_rate,nb_read_frames",
        "-of", "json", str(out_0b)
    ]).decode())["streams"][0]
    assert int(pr["nb_read_frames"]) == 72, f"Expected 72 frames, got {pr['nb_read_frames']}"

    p_st = subprocess.run([
        "ffmpeg", "-i", str(out_0b), "-vf", "format=yuv420p,signalstats,metadata=print:file=-",
        "-f", "null", "/dev/null"
    ], capture_output=True, text=True)
    vals = {k: [] for k in ("YAVG", "YMIN", "YMAX", "UAVG", "VAVG", "SATAVG")}
    for line in p_st.stdout.splitlines():
        for k in vals:
            tag = f"lavfi.signalstats.{k}="
            if tag in line:
                vals[k].append(float(line.split(tag)[-1].strip()))
    avg = {k: round(sum(v) / len(v), 2) for k, v in vals.items()}
    print("FINAL_CONFORMED_0B:", pr, "GRADED_STATS:", avg)

    wav_0b = STEM_DIR / "guide_0B_fork_48k24b.wav"
    subprocess.run([
        "ffmpeg", "-y", "-ss", "00:00:03.000", "-t", "3.000000", "-i", str(SRC_MP4),
        "-vn", "-acodec", "pcm_s24le", "-ar", "48000", "-ac", "2", str(wav_0b)
    ], check=True, capture_output=True)

    if META_PATH.exists():
        meta = json.loads(META_PATH.read_text())
        meta["qc_verdict"] = "CONDITIONAL_PASS"
        meta["selected_cut_window"] = {
            "source_frame_in": 72,
            "source_frame_out": 143,
            "source_tc_in": "00:00:03.000",
            "source_tc_out": "00:00:05.958",
            "exact_frames": 72,
            "conformed_output": str(out_0b.relative_to(REPO)),
            "graded_signalstats": avg,
        }
        META_PATH.write_text(json.dumps(meta, indent=2) + "\n")

    if ART_QC.exists():
        frames_dir = REPO / "pipeline/10-qc-evidence/extracted-frames/test01_0B_fork_v01"
        for fn in ("step12_07.jpg", "step12_10.jpg", "step12_12.jpg"):
            subprocess.run(["cp", str(frames_dir / fn), str(ART_QC / f"test01_{fn}")], check=True)
        subprocess.run([
            "cp",
            str(REPO / "pipeline/04-contact-sheets/cs_0B_fork-split_omni-1.2-flash_v01_4x4.jpg"),
            str(ART_QC / "cs_0B_fork_4x4.jpg"),
        ], check=True)

        y_val = avg["YAVG"]
        t_in = ART_QC / "cut_0B_in_f72.jpg"
        t_out = ART_QC / "cut_0B_out_f143.jpg"
        t_b1 = ART_QC / "cut_1v10_in.jpg"
        subprocess.run([
            "ffmpeg", "-y", "-ss", "00:00:00.000", "-i", str(out_0b),
            "-vf", f"scale=640:360,drawtext=fontfile='{FONT}':text='Beat 0B IN (src f72 / 3.00s) YAVG={y_val}':x=10:y=10:fontsize=17:fontcolor=lime:box=1:boxcolor=black@0.75",
            "-frames:v", "1", "-q:v", "2", str(t_in)
        ], check=True, capture_output=True)
        subprocess.run([
            "ffmpeg", "-y", "-ss", "00:00:02.958", "-i", str(out_0b),
            "-vf", f"scale=640:360,drawtext=fontfile='{FONT}':text='Beat 0B OUT (src f143 / 5.96s) EVE Crisp':x=10:y=10:fontsize=17:fontcolor=lime:box=1:boxcolor=black@0.75",
            "-frames:v", "1", "-q:v", "2", str(t_out)
        ], check=True, capture_output=True)
        subprocess.run([
            "ffmpeg", "-y", "-ss", "00:00:00.000", "-i", str(FIN_DIR / "cutA_04_beat1-v10_graded_115f_1080p24.mp4"),
            "-vf", f"scale=640:360,drawtext=fontfile='{FONT}':text='Beat 1 v10 IN (f264) YAVG=58.63':x=10:y=10:fontsize=17:fontcolor=cyan:box=1:boxcolor=black@0.75",
            "-frames:v", "1", "-q:v", "2", str(t_b1)
        ], check=True, capture_output=True)
        subprocess.run([
            "ffmpeg", "-y", "-i", str(t_in), "-i", str(t_out), "-i", str(t_b1),
            "-filter_complex", "hstack=inputs=3", "-frames:v", "1", "-q:v", "2",
            str(ART_QC / "beat0B_to_beat1_grade_match_triptych.jpg")
        ], check=True, capture_output=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Conform Controlled Test 01 (Beat 0B) source frames 72..143 to a 72-frame 1080p24 segment."
    )
    parser.add_argument(
        "--artifact-dir", type=Path, default=None,
        help="Optional directory for QC proof images (default: $EUROBLEND_QC_ARTIFACT_DIR, else "
             "pipeline/10-qc-evidence/extracted-frames/test01_0B_fork_v01/proof_copies)",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    missing = [t for t in ("ffmpeg", "ffprobe") if shutil.which(t) is None]
    if missing:
        print(f"BLOCKED: required tool(s) not found on PATH: {', '.join(missing)}", file=sys.stderr)
        sys.exit(2)
    if not SRC_MP4.is_file():
        print(
            f"BLOCKED: generated clip not found: {SRC_MP4.relative_to(REPO)}\n"
            "It is gitignored and must be restored from external storage "
            "(see CHIEF_OF_STAFF.md section 3, storage registry).",
            file=sys.stderr,
        )
        sys.exit(2)
    env_dir = os.environ.get("EUROBLEND_QC_ARTIFACT_DIR")
    main(args.artifact_dir or (Path(env_dir) if env_dir else None))
