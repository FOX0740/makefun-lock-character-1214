#!/usr/bin/env python3
"""Write a reusable character-consistency AI video formula.

The gate accepts UTF-8 text of 1 to 1000 characters at /output/entry.txt.
Only the Python standard library is used, and the output is deterministic.
"""

import os

# Condensed to fit the 1000-character gate while keeping every required
# element: lock sheet, shot template, continuity, sound, QC and fixes.
FORMULA = (
    "LOCK THE LOOK\n"
    "1 SHEET (once): front/side/back/3-4, 6 expressions, 3 poses. Paste ID "
    "verbatim every prompt, never paraphrase: 'Milo,9, round face, amber "
    "eyes, copper bob+left cowlick, 3 heads tall, teal hoodie, mustard "
    "scarf, navy shorts, sneakers; cel-shade, thick ink.'\n"
    "2 SHOT: [ID]+[1 action]+[place/time]+[size/lens/move]+[light]+[style]. "
    "Negative:'new face/hair/outfit, extra fingers, morph, text, watermark, "
    "photo.'\n"
    "3 CONTINUITY: same seed; ref image w=0.8-0.95/LoRA if avail.; open on "
    "prev last frame; lock wardrobe/props/bg; change 1 variable/gen; log "
    "seed+settings.\n"
    "4 SOUND: 1 fixed voice (preset/clone,pitch,pace,emotion); dialogue "
    "first, lip-sync to waveform; ambience -30dB, music ducked -18dB under "
    "voice, SFX on action frame.\n"
    "5 QC: reject drift/flicker/warped hands; deflicker>interpolate "
    "24/30fps>upscale 2x last; 1080x1920/1920x1080 H.264, -14 LUFS, "
    "captions+sidecar.\n"
    "FIX: drift +ref w -motion; flicker lock seed/CFG, shorten; lips redo "
    "slower; style restore ID+negative."
)


def main() -> None:
    assert 1 <= len(FORMULA) + 1 <= 1000 and FORMULA.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
