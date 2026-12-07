#!/usr/bin/env python3
"""Milo's Rain Lantern - Best AI Video Formula for Animation (make.fun).

Writes the 999-character formula to /output/entry.txt.
Deterministic: the same bytes on every run, verified by a pinned sha256.
"""

import hashlib
import os
from pathlib import Path

ENTRY = """MILO'S RAIN LANTERN - Pika 2.2 + ElevenLabs + DaVinci. One bible, seed, voice, look; every scene opens on the previous scene's last frame.
BIBLE (verbatim in every prompt): "small orange tabby cat, big green eyes, blue knitted scarf, Pixar-style 3D, soft warm light." Seed 20261207; ref Milo.png 0.8. Never reword.
TEMPLATE: [BIBLE] [STYLE] S{n}: [ACTION]; 1080x1920 9:16, 24fps, 5s, locked cam, slow ease.
STYLE: same as bible; gold lantern glow #FFC46B, blue rain.
S1: Milo walks alone in gentle rain, lantern unlit, paw-height track.
S2: Lantern lights warm gold, rain turns to sparkles, slow push-in on his smile.
S3: Milo shares the light with friends under one big umbrella, wide, slow lean-in.
SOUND: ElevenLabs "Milo-warm", one voice ID, stability 0.45; same meow every scene; rain -24dB; piano 66 BPM -28dB; master -14 LUFS.
FLOW: 1 sheet 2 stills 3 animate 4 audio 5 grade 6 QC.
QC: check each scene vs frame 1: scarf, eyes, seed, voice. Drift? Regenerate, same seed; never edit the bible."""

ENTRY_SHA256 = "59dd85d6a09fb7eb87997c08bea0c3b1d7152de6e4096c50a7e583c347c3a4ac"


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    out.write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    assert digest == ENTRY_SHA256, f"sha256 mismatch: {digest}"
    print(f"wrote {out} ({len(data)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
