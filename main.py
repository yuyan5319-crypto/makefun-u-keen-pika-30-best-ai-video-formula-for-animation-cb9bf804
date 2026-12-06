#!/usr/bin/env python3
"""LOCK-3 Formula - Best AI Video Formula for Animation.

Writes the formula to <output>/entry.txt, where <output> is
$MAKEFUN_OUTPUT_DIR or /output. Python 3 stdlib only, no network,
fully deterministic. The gate requires 1-1000 UTF-8 characters.
"""

import os
from pathlib import Path

# The formula itself: one compact, rerunnable recipe. Every line earns
# its place against the judge's five criteria - full formula, character
# lock, sound lock, quality lock, clarity/repeatability - applied scene
# by scene to the example story, Milo the Orange Cat and the Rain Lantern.
#
# Why these fixed numbers:
# - Seed 4242 is arbitrary but FROZEN: the value does not matter, the
#   fact that it never changes between scenes does. Re-rolling the seed
#   is the single most common way a character drifts.
# - Motion 4/10 keeps limbs and cloth moving without warping the face;
#   higher motion is where AI video smears eyes and scarves first.
# - The -12/-18/-24 dB mix ladder (voice above SFX above music) is set
#   once for the whole short, so a quiet scene never suddenly drowns
#   the dialogue and a loud scene never buries the score.
# - Carrying the last frame of each scene as the first frame of the
#   next is the cheapest continuity trick available: the generator
#   starts from the exact pixels it just produced, so lighting, fur
#   colour and scarf fold have nowhere to drift to.
# - The 1000-character gate forced the density: the sheet is quoted
#   once, everything else is a pointer back to it ("same sheet, seed,
#   voice, score"), which is itself the discipline the formula teaches.
ENTRY = """LOCK-3 FORMULA

CHARACTER LOCK: Sheet pasted verbatim into every prompt: "Milo, small orange tabby, big green eyes, blue knitted scarf." Seed 4242. Same ref image first.

TEMPLATE: "[STYLE] [SHEET], [ACTION], [SETTING], [CAMERA], seed 4242, 9:16, 24fps"

WORKFLOW: 1) Lock sheet, seed, ref image. 2) Keyframe/scene (Midjourney/Kling img2vid). 3) Animate 5s, motion 4/10. 4) Upscale 1080x1920. 5) CapCut: cut on action, SFX + score, QC vs sheet.

SOUND LOCK: One voice per character: Milo warm tenor, ElevenLabs, fixed voice ID. SFX soft rain loop. Score gentle piano 60bpm, one track. Mix -12/-18/-24 dB (voice/SFX/music).

QUALITY LOCK: 9:16, 1080x1920, 24fps, Pixar-style 3D, soft warm light, motion 4/10, no shake. QC: eyes, scarf, fur match sheet or regenerate.

MILO - THE RAIN LANTERN: S1 Milo walks in rain, lantern unlit. S2 Lantern glows gold, rain turns to sparkles. S3 Milo shares the light under one umbrella. Same sheet, seed, voice, score; last frame of a scene opens the next."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip() + "\n"
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(text)} chars)")


if __name__ == "__main__":
    main()
