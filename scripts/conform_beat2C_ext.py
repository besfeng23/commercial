#!/usr/bin/env python3
"""Conforms Beat 2C-ext (2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4) to its exact 77-frame (3.2083s) Cut A slot.

Timeline slot: Cut A frames 552..628 (77 exact frames = 3.2083s @ 24/1 fps).
Only run AFTER visual frame-by-frame QC selects the cleanest 77-frame rock-compression & puddle-splash window.
Preserves original downloaded Flow MP4 untouched byte-for-byte.
"""
import argparse
import json
import shutil
import sys
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SRC_MP4 = REPO / "pipeline" / "03-ai-generated-footage" / "2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4"
FIN_DIR = REPO / "pipeline" / "07-timeline-assets" / "finished_v2"
STEM_DIR = REPO / "pipeline" / "08-audio" / "stems_48k24b"
META_PATH = REPO / "pipeline" / "03-ai-generated-footage" / "2C-ext_hilux-stone-attack_omni-1.2-flash_v01.meta.json"

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
if not Path(FONT).exists():
    FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def main() -> None:
    parser = argparse.ArgumentParser(description="Conform verified 77-frame Beat 2C-ext window to 1080p24")
    parser.add_argument("--start-frame", type=int, required=True, help="Verified start frame (0-indexed) for 77-frame window")
    parser.add_argument("--brightness", type=float, default=-0.015, help="Storm grade match brightness offset")
    parser.add_argument("--contrast", type=float, default=1.04, help="Storm grade match contrast")
    parser.add_argument("--saturation", type=float, default=1.08, help="Storm grade match saturation")
    parser.add_argument("--verdict", type=str, default="PASS", help="Visual QC verdict (PASS or CONDITIONAL_PASS)")
    args = parser.parse_args()

    start_f = args.start_frame
    end_f_excl = start_f + 77
    end_f_incl = start_f + 76
    tc_in_sec = start_f / 24.0
    tc_out_sec = end_f_incl / 24.0

    FIN_DIR.mkdir(parents=True, exist_ok=True)
    STEM_DIR.mkdir(parents=True, exist_ok=True)

    out_mp4 = FIN_DIR / "cutA_07_beat2C-ext_graded_77f_1080p24.mp4"
    vf = (
        f"trim=start_frame={start_f}:end_frame={end_f_excl},setpts=PTS-STARTPTS,"
        "scale=1920:1080:flags=lanczos,"
        f"eq=brightness={args.brightness}:contrast={args.contrast}:saturation={args.saturation},"
        "colorbalance=bs=0.04:bm=0.04:bh=0.02:rs=-0.02:rm=-0.02,"
        "fps=24"
    )
    subprocess.run([
        "ffmpeg", "-y", "-i", str(SRC_MP4), "-vf", vf, "-an",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "24",
        str(out_mp4)
    ], check=True, capture_output=True)

    pr = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
        "-show_entries", "stream=width,height,r_frame_rate,avg_frame_rate,nb_read_frames",
        "-of", "json", str(out_mp4)
    ]).decode())["streams"][0]
    assert int(pr["nb_read_frames"]) == 77, f"Expected 77 frames, got {pr['nb_read_frames']}"

    p_st = subprocess.run([
        "ffmpeg", "-i", str(out_mp4), "-vf", "format=yuv420p,signalstats,metadata=print:file=-",
        "-f", "null", "/dev/null"
    ], capture_output=True, text=True)
    vals = {k: [] for k in ("YAVG", "YMIN", "YMAX", "UAVG", "VAVG", "SATAVG")}
    for line in p_st.stdout.splitlines():
        for k in vals:
            tag = f"lavfi.signalstats.{k}="
            if tag in line:
                vals[k].append(float(line.split(tag)[-1].strip()))
    avg = {k: round(sum(v) / len(v), 2) for k, v in vals.items()}
    print("FINAL_CONFORMED_2C_EXT:", pr, "GRADED_STATS:", avg)

    wav_out = STEM_DIR / "guide_2C_ext_48k24b.wav"
    subprocess.run([
        "ffmpeg", "-y", "-ss", f"{tc_in_sec:.3f}", "-t", f"{77.0/24.0:.6f}", "-i", str(SRC_MP4),
        "-vn", "-acodec", "pcm_s24le", "-ar", "48000", "-ac", "2", str(wav_out)
    ], check=True, capture_output=True)

    def fmt_tc(sec: float) -> str:
        m = int(sec // 60)
        s = sec - 60 * m
        return f"00:{m:02d}:{s:06.3f}"

    if META_PATH.exists():
        meta = json.loads(META_PATH.read_text())
        meta["qc_verdict"] = args.verdict
        meta["selected_cut_window"] = {
            "source_frame_in": start_f,
            "source_frame_out": end_f_incl,
            "source_tc_in": fmt_tc(tc_in_sec),
            "source_tc_out": fmt_tc(tc_out_sec),
            "exact_frames": 77,
            "conformed_output": str(out_mp4.relative_to(REPO)),
            "graded_signalstats": avg,
        }
        META_PATH.write_text(json.dumps(meta, indent=2) + "\n")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        main()  # argparse prints help and exits before any file access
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
    main()
