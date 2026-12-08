#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula - make.fun entry program.
Writes the entry text to /output/entry.txt. Deterministic: no network,
no randomness, no clock. The output path may be overridden for local
testing with the ENTRY_OUTPUT_DIR environment variable.
"""
import os

ENTRY = "CHARACTER LOCK (paste in every scene prompt): 'Milo, a small orange tabby cat, green eyes, cream belly, red scarf, same proportions and scarf knot, 3/4 view.' SOUND LOCK: rain loop -18dB, lantern hum 220Hz drone, no voice, piano motif in C major, identical mix every scene. LIGHT LOCK: lantern is the only warm light; moonlight stays cool blue, never mixed. WORKFLOW: 1) storyboard 6 scenes: rainy street, lantern found, glow, storm, shelter, dawn; 2) Runway Gen-4, seed 42, 24fps, 16:9, same character block each scene; 3) DaVinci grade: teal shadows, warm lantern amber, one LUT. CAMERA: slow dolly-in, eye-level, lantern frame-right as the light source. CHECK: verify each rendered frame against the character lock before the next scene; re-render on any drift. Reject any shot where scarf, eyes, or lantern colour drift."

MAX_CHARS = 1000

def main():
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)}/{MAX_CHARS} chars")

if __name__ == "__main__":
    main()
