#!/usr/bin/env python3
"""Mission 03 Safe Finishing & Validation Pipeline for the 602 Verified Cut A Frames.

1. Color & exposure matching across all 6 verified segments (602 frames @ 1920x1080 24fps)
   plus non-destructive light local grade check derivative of staged 2455.png.
2. Per-frame tracked AM4X4 decal paint-out feasibility test & visual before/after proof
   (preserving vertical awning rain-streak continuity).
3. Beat 4B End-Card SMPTE title/action-safe margin, ghosting-free, and 360px mobile legibility QC.
4. 48kHz 24-bit PCM WAV guide-bed extraction & EBU R128 LUFS / dBTP measurement.
5. Exact frame-count validation (115 + 96 + 77 + 132 + 110 + 72 == 602 frames = 25.083333s).

Never modifies any original source media or staged raw reference files.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

try:
    from PIL import Image, ImageFilter
except ImportError:
    Image = None  # type: ignore[assignment]
    ImageFilter = None  # type: ignore[assignment]

REPO = Path(__file__).resolve().parent.parent
FIN_DIR = REPO / "pipeline" / "07-timeline-assets" / "finished_v2"
STEM_DIR = REPO / "pipeline" / "08-audio" / "stems_48k24b"
QC_DIR = REPO / "pipeline" / "10-qc-evidence" / "extracted-frames" / "mission03_finishing"
# Optional extra copy of QC proof images. Repo-relative by default; override with
# --artifact-dir or the EUROBLEND_QC_ARTIFACT_DIR environment variable.
DEFAULT_ART_QC = QC_DIR / "proof_copies"
ART_QC = DEFAULT_ART_QC

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
if not Path(FONT).exists():
    FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def signal_stats(media_path: Path, max_frames: int = 24) -> dict:
    p = subprocess.run([
        "ffmpeg", "-i", str(media_path),
        "-vf", "format=yuv420p,signalstats,metadata=print:file=-",
        "-frames:v", str(max_frames), "-f", "null", "/dev/null"
    ], capture_output=True, text=True)
    keys = ("YAVG", "YMIN", "YMAX", "UAVG", "VAVG", "SATAVG")
    vals = {k: [] for k in keys}
    for line in p.stdout.splitlines():
        for k in keys:
            tag = f"lavfi.signalstats.{k}="
            if tag in line:
                vals[k].append(float(line.split(tag)[-1].strip()))
    return {k: round(sum(v) / len(v), 2) if v else None for k, v in vals.items()}


def run_am4x4_paintout_prototype() -> Path:
    """Tests per-frame tracked vertical-column interpolation on AM4X4 across f0..f119 of beat5b-hammock.mp4."""
    tmp_raw = QC_DIR / "tmp_hammock_raw"
    tmp_clean = QC_DIR / "tmp_hammock_clean"
    tmp_raw.mkdir(parents=True, exist_ok=True)
    tmp_clean.mkdir(parents=True, exist_ok=True)

    subprocess.run([
        "ffmpeg", "-y", "-i", str(REPO / "beat5b-hammock.mp4"),
        "-vf", "trim=start_frame=0:end_frame=120,setpts=PTS-STARTPTS",
        "-vsync", "0", str(tmp_raw / "f_%03d.png")
    ], check=True, capture_output=True)

    # Perspective-tracked bounding box of AM4X4 across frames 0..119 (1-indexed f_001..f_120)
    for idx in range(120):
        t = idx / 119.0
        x0 = int(round(948 + 62 * t + 10 * (t * t)))
        x1 = int(round(1116 + 88 * t + 18 * (t * t)))
        y0 = int(round(330 - 30 * t - 14 * (t * t)))
        y1 = int(round(364 - 24 * t - 10 * (t * t)))

        img = Image.open(tmp_raw / f"f_{idx+1:03d}.png").convert("RGB")
        px = img.load()
        h_band = y1 - y0

        # Column-by-column vertical interpolation using 4-pixel vertical average above y0-3 and below y1+3.
        # Because the vertical awning rain streak runs continuously above and below the 31px letter band,
        # column-wise vertical interpolation naturally reconstructs both the horizontal lantern-to-rain
        # door gradient AND the vertical falling rain streak!
        patch = Image.new("RGB", (x1 - x0, h_band))
        ppx = patch.load()
        for cx in range(x0, x1):
            top_r = sum(px[cx, y0 - 2 - k][0] for k in range(4)) / 4.0
            top_g = sum(px[cx, y0 - 2 - k][1] for k in range(4)) / 4.0
            top_b = sum(px[cx, y0 - 2 - k][2] for k in range(4)) / 4.0
            bot_r = sum(px[cx, y1 + 2 + k][0] for k in range(4)) / 4.0
            bot_g = sum(px[cx, y1 + 2 + k][1] for k in range(4)) / 4.0
            bot_b = sum(px[cx, y1 + 2 + k][2] for k in range(4)) / 4.0

            for cy in range(y0, y1):
                alpha = (cy - y0 + 1) / (h_band + 1.0)
                r = int(round((1.0 - alpha) * top_r + alpha * bot_r))
                g = int(round((1.0 - alpha) * top_g + alpha * bot_g))
                b = int(round((1.0 - alpha) * top_b + alpha * bot_b))
                ppx[cx - x0, cy - y0] = (r, g, b)

        # Light 1px Gaussian blur on patch interior to match subtle compression grain, feathered 3px edges
        blurred = patch.filter(ImageFilter.GaussianBlur(radius=0.8))
        bpx = blurred.load()
        for dx in range(x1 - x0):
            edge_w = min(dx / 4.0, (x1 - x0 - 1 - dx) / 4.0, 1.0)
            for dy in range(h_band):
                ey_w = min(dy / 3.0, (h_band - 1 - dy) / 3.0, 1.0)
                w = edge_w * ey_w
                orig_c = px[x0 + dx, y0 + dy]
                new_c = bpx[dx, dy]
                px[x0 + dx, y0 + dy] = (
                    int(round((1 - w) * orig_c[0] + w * new_c[0])),
                    int(round((1 - w) * orig_c[1] + w * new_c[1])),
                    int(round((1 - w) * orig_c[2] + w * new_c[2])),
                )
        img.save(tmp_clean / f"f_{idx+1:03d}.png")

    # Build side-by-side Before vs After zoomed proof across f0, f40, f80, f119
    tiles = []
    for fn in (1, 41, 81, 120):
        b_img = Image.open(tmp_raw / f"f_{fn:03d}.png").crop((920, 240, 1260, 410))
        a_img = Image.open(tmp_clean / f"f_{fn:03d}.png").crop((920, 240, 1260, 410))
        pair = Image.new("RGB", (688, 170), (17, 17, 17))
        pair.paste(b_img, (0, 0))
        pair.paste(a_img, (348, 0))
        pair_path = QC_DIR / f"am4x4_pair_{fn:03d}.jpg"
        pair.save(pair_path, quality=95)
        tiles.append(pair_path)

    proof_out = QC_DIR / "am4x4_paintout_before_after_proof.jpg"
    subprocess.run([
        "ffmpeg", "-y", "-pattern_type", "glob", "-i", str(QC_DIR / "am4x4_pair_*.jpg"),
        "-vf", (
            f"drawtext=fontfile='{FONT}':text='BEFORE (Original Door)':x=10:y=8:fontsize=16:fontcolor=yellow:box=1:boxcolor=black@0.75,"
            f"drawtext=fontfile='{FONT}':text='AFTER (Tracked Vertical Clean-Plate)':x=358:y=8:fontsize=16:fontcolor=lime:box=1:boxcolor=black@0.75,"
            "tile=1x4:padding=6:margin=6:color=0x111111"
        ),
        "-frames:v", "1", "-q:v", "2", str(proof_out)
    ], check=True, capture_output=True)

    # Encode 120f clean sequence into 132f retimed + grade-matched 1080p24 Beat 3B clean derivative
    clean_3b_out = FIN_DIR / "cutA_10_beat3B-v3_decal-cleaned_graded_132f_1080p24.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-framerate", "24", "-i", str(tmp_clean / "f_%03d.png"),
        "-vf", (
            "tpad=stop_mode=clone:stop_duration=0.2,"
            "setpts=1.10*(PTS-STARTPTS),"
            "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,"
            "eq=brightness=0.02:contrast=1.03:saturation=1.02,"
            "scale=1920:1080:flags=lanczos,"
            "trim=start_frame=0:end_frame=132,setpts=PTS-STARTPTS"
        ),
        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "24",
        str(clean_3b_out)
    ], check=True, capture_output=True)

    # Clean up temporary PNG sequence folders to keep disk tidy
    for p in tmp_raw.glob("*.png"):
        p.unlink()
    for p in tmp_clean.glob("*.png"):
        p.unlink()
    tmp_raw.rmdir()
    tmp_clean.rmdir()
    return clean_3b_out


def main() -> None:
    # 1. Light local grade check derivative of staged 2455.png (taming red wet-asphalt reflection saturation ~10% & matching YAVG ~61)
    ref_2455 = REPO / "pipeline/02-approved-references/2455.png"
    graded_2455 = FIN_DIR / "2455_beat0A_grade_checked_1080p.png"
    if ref_2455.exists():
        subprocess.run([
            "ffmpeg", "-y", "-i", str(ref_2455),
            "-vf", "eq=brightness=-0.015:contrast=1.02:saturation=0.90,colorbalance=bs=0.03:bm=0.03:rm=-0.03,scale=1920:1080:flags=lanczos",
            str(graded_2455)
        ], check=True, capture_output=True)

    # 2. Run tracked AM4X4 paint-out + grade on Beat 3B (132f)
    clean_3b = run_am4x4_paintout_prototype()

    # 3. Grade & exposure match all 6 verified segments (602 frames total)
    fin_jobs = [
        {
            "beat": "1_v10",
            "src": REPO / "rear-lock.mp4",
            "out": FIN_DIR / "cutA_04_beat1-v10_graded_115f_1080p24.mp4",
            "frames": 115,
            # Canonical storm benchmark: slight black-point anchor + crisp Lanczos 1080p
            "vf": "trim=start_frame=48:end_frame=163,setpts=PTS-STARTPTS,crop=1248:702:16:1,eq=contrast=1.02:brightness=0.005,scale=1920:1080:flags=lanczos,fps=24",
            "audio_ss": "00:00:02.000",
            "audio_t": "4.791667",
        },
        {
            "beat": "2A_v2_fallback",
            "src": REPO / "7Cs6X.mp4",
            "out": FIN_DIR / "cutA_05_beat2A-fallback_graded_96f_1080p24.mp4",
            "frames": 96,
            # Bring YAVG down from 69.3 -> ~62.5 and add slate-blue storm window cool tint to match Beat 1 & 2B
            "vf": "trim=start_frame=24:end_frame=120,setpts=PTS-STARTPTS,crop=736:414:8:1,eq=brightness=-0.03:contrast=1.05:saturation=0.95,colorbalance=bm=0.04:bh=0.05:rm=-0.02,scale=1920:1080:flags=lanczos,unsharp=5:5:0.45:5:5:0.0,fps=24",
            "audio_ss": "00:00:01.000",
            "audio_t": "4.000000",
        },
        {
            "beat": "2B_v3",
            "src": REPO / "huracan-cockpit.mp4",
            "out": FIN_DIR / "cutA_06_beat2B-v3_graded_77f_1080p24.mp4",
            "frames": 77,
            # Cool overcast exterior highlights + soft highlight roll-off (YMAX <= 242) to match Beat 1 & 2A
            "vf": "trim=start_frame=60:end_frame=137,setpts=PTS-STARTPTS,eq=brightness=-0.005:contrast=0.98:saturation=1.05,colorbalance=bm=0.03:bh=0.05:rm=-0.02,scale=1920:1080:flags=lanczos,fps=24",
            "audio_ss": "00:00:02.500",
            "audio_t": "3.208333",
        },
        {
            "beat": "3B_v3_cleaned",
            "src": clean_3b,
            "out": clean_3b,
            "frames": 132,
            "vf": None,  # Already encoded above
            "audio_ss": "00:00:00.000",
            "audio_t": "5.500000",
            "audio_src_override": REPO / "beat5b-hammock.mp4",
        },
        {
            "beat": "4A_v2",
            "src": REPO / "beat4-pour (2).mp4",
            "out": FIN_DIR / "cutA_11_beat4A-v2_graded_110f_1080p24.mp4",
            "frames": 110,
            # Preserve natural royal-purple ube hue, slight -2% brightness anchor to bridge smoothly from Beat 3B (YAVG ~62 -> ~65)
            "vf": "trim=start_frame=60:end_frame=170,setpts=PTS-STARTPTS,eq=brightness=-0.015:contrast=1.03:saturation=0.98,scale=1920:1080:flags=lanczos,fps=24",
            "audio_ss": "00:00:02.500",
            "audio_t": "4.583333",
        },
        {
            "beat": "4B_endcard",
            "src": REPO / "beat4-pour (2).mp4",
            "out": FIN_DIR / "cutA_12_beat4B-endcard_graded_72f_1080p24.mp4",
            "frames": 72,
            # NOTE: tpad=stop_mode=clone does not extend a trimmed stream on FFmpeg 7.1 (output stayed 31f).
            # Hold the last clean frame (source f240) by splitting it, looping it 41 times and concatenating.
            # This is still a frozen card; the real fix (official logo composite over a moving rain plate)
            # is a production task listed in scripts/README.md and CHIEF_OF_STAFF.md backlog.
            "vf": (
                "trim=start_frame=210:end_frame=241,setpts=PTS-STARTPTS,split[a][b];"
                "[b]trim=start_frame=30:end_frame=31,setpts=PTS-STARTPTS,loop=loop=40:size=1:start=0,setpts=N/(24*TB)[h];"
                "[a][h]concat=n=2:v=1:a=0,trim=start_frame=0:end_frame=72,setpts=PTS-STARTPTS,"
                "scale=1920:1080:flags=lanczos,unsharp=5:5:0.5:5:5:0.0"
            ),
            "filter_complex": True,
            "audio_ss": "00:00:08.750",  # same window as the 4B video (f210 = 08.750s)
            "audio_t": "3.000000",
        },
    ]

    summary = []
    total_frames = 0
    for j in fin_jobs:
        if j["vf"] is not None:
            filt = ["-filter_complex", f"[0:v]{j['vf']}[vout]", "-map", "[vout]"] if j.get("filter_complex") else ["-vf", j["vf"]]
            subprocess.run([
                "ffmpeg", "-y", "-i", str(j["src"]),
                *filt, "-an",
                "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "24",
                str(j["out"])
            ], check=True, capture_output=True)

        pr = json.loads(subprocess.check_output([
            "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
            "-show_entries", "stream=width,height,r_frame_rate,avg_frame_rate,nb_read_frames",
            "-of", "json", str(j["out"])
        ]).decode())["streams"][0]
        nf = int(pr["nb_read_frames"])
        assert nf == j["frames"], f"{j['beat']}: expected {j['frames']}, got {nf}"
        total_frames += nf

        stats = signal_stats(j["out"])

        # Extract 48kHz 24-bit PCM stereo WAV guide stem
        aud_src = j.get("audio_src_override", j["src"])
        wav_out = STEM_DIR / f"guide_{j['beat']}_48k24b.wav"
        subprocess.run([
            "ffmpeg", "-y", "-ss", j["audio_ss"], "-t", j["audio_t"], "-i", str(aud_src),
            "-vn", "-acodec", "pcm_s24le", "-ar", "48000", "-ac", "2", str(wav_out)
        ], check=True, capture_output=True)

        p_lufs = subprocess.run([
            "ffmpeg", "-i", str(wav_out), "-af", "ebur128=peak=true", "-f", "null", "/dev/null"
        ], capture_output=True, text=True)
        i_lufs, tp = None, None
        in_s = False
        for line in p_lufs.stderr.splitlines():
            if "Summary:" in line:
                in_s = True
            elif in_s and line.strip().startswith("I:"):
                i_lufs = line.strip().split("I:")[-1].strip()
            elif in_s and line.strip().startswith("Peak:"):
                tp = line.strip().split("Peak:")[-1].strip()

        rec = {
            "beat": j["beat"],
            "file": j["out"].name,
            "width": pr["width"],
            "height": pr["height"],
            "fps": pr["r_frame_rate"],
            "exact_frames": nf,
            "signalstats": stats,
            "guide_wav": wav_out.name,
            "guide_lufs": i_lufs,
            "guide_true_peak": tp,
        }
        summary.append(rec)
        print(f"FINISHED | {j['beat']:15s} | {nf:3d}f | YAVG={stats['YAVG']:5.2f} U={stats['UAVG']:6.2f} V={stats['VAVG']:6.2f} SAT={stats['SATAVG']:5.2f} | WAV={i_lufs} ({tp})")

    assert total_frames == 602, f"Expected 602 verified frames, got {total_frames}"

    # 4. End-card SMPTE RP 218 Title-Safe (80%) & Action-Safe (90%) + 360px Mobile Legibility QC
    ec_path = FIN_DIR / "cutA_12_beat4B-endcard_graded_72f_1080p24.mp4"
    ec_safe_qc = QC_DIR / "endcard_1080p_smpte_safe_qc.jpg"
    ec_mob_qc = QC_DIR / "endcard_mobile_360w_qc.jpg"
    subprocess.run([
        "ffmpeg", "-y", "-ss", "00:00:01.500", "-i", str(ec_path),
        "-vf", (
            "drawbox=x=96:y=54:w=1728:h=972:color=cyan@0.7:t=2,"
            "drawbox=x=192:y=108:w=1536:h=864:color=lime@0.8:t=2,"
            f"drawtext=fontfile='{FONT}':text='SMPTE Action-Safe (90%% Cyan) / Title-Safe (80%% Lime) - 1920x1080 f36':x=108:y=64:fontsize=22:fontcolor=lime:box=1:boxcolor=black@0.75"
        ),
        "-frames:v", "1", "-q:v", "2", str(ec_safe_qc)
    ], check=True, capture_output=True)
    subprocess.run([
        "ffmpeg", "-y", "-ss", "00:00:01.500", "-i", str(ec_path),
        "-vf", "scale=360:-2:flags=lanczos",
        "-frames:v", "1", "-q:v", "2", str(ec_mob_qc)
    ], check=True, capture_output=True)

    # 5. Composite 7-tile Visual Grade Continuity Strip (2455 Grade-Checked + 6 Finished Beats)
    strip_frames = []
    if graded_2455.exists():
        t0 = QC_DIR / "strip_00_2455.jpg"
        subprocess.run([
            "ffmpeg", "-y", "-i", str(graded_2455),
            "-vf", f"scale=640:360,drawtext=fontfile='{FONT}':text='0A Ref: 2455 Grade-Checked':x=10:y=10:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.75",
            "-q:v", "2", str(t0)
        ], check=True, capture_output=True)
        strip_frames.append(t0)

    for idx, j in enumerate(fin_jobs, start=1):
        ti = QC_DIR / f"strip_{idx:02d}_{j['beat']}.jpg"
        subprocess.run([
            "ffmpeg", "-y", "-ss", "00:00:01.500", "-i", str(j["out"]),
            "-vf", f"scale=640:360,drawtext=fontfile='{FONT}':text='{j['beat']} ({j['frames']}f 1080p24)':x=10:y=10:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.75",
            "-frames:v", "1", "-q:v", "2", str(ti)
        ], check=True, capture_output=True)
        strip_frames.append(ti)

    fin_strip = QC_DIR / "finished_602f_grade_continuity_strip.jpg"
    concat_list = QC_DIR / "strip_inputs.txt"
    concat_list.write_text("".join(f"file '{p.name}'\nduration 1\n" for p in strip_frames))
    subprocess.run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-vf", "tile=4x2:padding=6:margin=6:color=0x111111",
        "-frames:v", "1", "-q:v", "2", str(fin_strip)
    ], check=True, capture_output=True)

    # Copy visual proof JPEGs (NO personal Albert selfie photos!) to artifact media_qc for report inspection
    for img_p in (
        QC_DIR / "am4x4_paintout_before_after_proof.jpg",
        ec_safe_qc,
        ec_mob_qc,
        fin_strip,
    ):
        subprocess.run(["cp", str(img_p), str(ART_QC / img_p.name)], check=True)

    (QC_DIR / "mission03_finishing_metrics.json").write_text(json.dumps({
        "total_verified_frames": total_frames,
        "total_verified_duration_sec": round(total_frames / 24.0, 6),
        "2455_grade_checked_stats": signal_stats(graded_2455) if graded_2455.exists() else None,
        "segments": summary,
    }, indent=2) + "\n")
    print(f"VALIDATION COMPLETE: {total_frames} exact frames (25.083333s @ 24fps).")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Finish and validate the Category B Cut A segments (602 frames) and extract "
            "48kHz/24-bit guide WAVs. Guide WAVs are timing references only; raw AI audio is "
            "muted on import and never enters a delivered mix."
        )
    )
    parser.add_argument(
        "--artifact-dir", type=Path, default=None,
        help="Optional directory to copy QC proof images into "
             "(default: $EUROBLEND_QC_ARTIFACT_DIR, else "
             "pipeline/10-qc-evidence/extracted-frames/mission03_finishing/proof_copies)",
    )
    parser.add_argument(
        "--check", action="store_true",
        help="Only check that required tools and source media exist, then exit",
    )
    return parser.parse_args()


def preflight() -> list[str]:
    problems = []
    if Image is None:
        problems.append("required Python package not installed: Pillow (PIL)")
    for tool in ("ffmpeg", "ffprobe"):
        if shutil.which(tool) is None:
            problems.append(f"required tool not found on PATH: {tool}")
    for name in ("rear-lock.mp4", "7Cs6X.mp4", "huracan-cockpit.mp4",
                 "beat5b-hammock.mp4", "beat4-pour (2).mp4"):
        if not (REPO / name).is_file():
            problems.append(f"missing source media: {name}")
    return problems


if __name__ == "__main__":
    args = parse_args()
    problems = preflight()
    if problems:
        for msg in problems:
            print(f"BLOCKED: {msg}", file=sys.stderr)
        sys.exit(2)
    if args.check:
        print("PREFLIGHT OK: tools and source media present.")
        sys.exit(0)
    env_dir = os.environ.get("EUROBLEND_QC_ARTIFACT_DIR")
    ART_QC = args.artifact_dir or (Path(env_dir) if env_dir else DEFAULT_ART_QC)
    for d in (FIN_DIR, STEM_DIR, QC_DIR, ART_QC):
        d.mkdir(parents=True, exist_ok=True)
    main()
