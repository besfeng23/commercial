# 03 — AI-Generated Footage Staging & Provenance Standard

Downloaded Google Flow clips are staged in `pipeline/03-ai-generated-footage/` for automated technical and continuity QC before editorial selection. Binary `.mp4`/`.mov` files here are ignored by Git via `.gitignore` until explicitly authorized.

## Naming Convention

```text
<beat>_<shot-slug>_<flow-model>_v<NN>.mp4
<beat>_<shot-slug>_<flow-model>_v<NN>.meta.json
```

Examples:
- `0B_fork-split_veo-3.1_v01.mp4`
- `0A_launch-rolloff_veo-3.1_v01.mp4`
- `2C-ext_hilux-stone-attack_veo-3.1_v01.mp4`
- `2C-cab_albert-shortcut_veo-3.1_v01.mp4`
- `3A_summit-reunion_veo-3.1_v01.mp4`

## Required Sidecar Metadata (`.meta.json`)

Every generated clip must be accompanied by a lightweight committed or local JSON sidecar recording provenance:

```json
{
  "beat": "0B",
  "shot_id": "CUTA-0B-FORK",
  "tool": "Google Flow",
  "mode": "Ingredients to Video",
  "model": "Veo 3.1",
  "aspect_ratio": "16:9",
  "prompt_file": "pipeline/05-production-prompts/test-01-controlled-hilux-fork-0B.md",
  "reference_inputs": [
    {"file": "2455.png", "sha256": "<record-after-staging>"},
    {"file": "1798467263955.jpg", "git_blob_sha": "5db2fcb39356de8b649930ae5f08c19a76504ab3"}
  ],
  "credits_spent": 0,
  "generated_at_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "qc_status": "PENDING_REVIEW"
}
```

## Mandatory Post-Download QC Command

Immediately after placing any downloaded Flow MP4 into this directory, run:

```bash
python3 scripts/generate_media_qc.py pipeline/03-ai-generated-footage
```

Visually inspect the generated contact sheet in `pipeline/04-contact-sheets/` against the shot's acceptance criteria in `pipeline/06-shot-specifications/cut-a-shot-classification-and-specs.md` before spending credits on additional shots.
