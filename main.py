"""One Image: Grandpa Napping Through His Own Birthday Surprise.

Copies the bundled entry.png (1024x1024 JPEG bytes, under the 1 MiB
gate) to the output directory. Standard library only.

The image: grandpa asleep in his armchair, party hat slid over his
eyes, frosting in his moustache and an empty dessert plate on his lap,
while his family freezes mid-surprise around him and the birthday
cake beside him is already missing exactly one slice.
"""
import os
import sys


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(here, "entry.png"), "rb") as f:
        payload = f.read()
    # Gate guard: whole JPEG or PNG, at most 1 MiB (1024x1024 by construction).
    assert payload[:3] == b"\xff\xd8\xff" or payload[:8] == b"\x89PNG\r\n\x1a\n"
    assert 0 < len(payload) <= 1_048_576, len(payload)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as f:
        f.write(payload)
    os.chmod(dst, 0o644)
    print(f"wrote {dst} ({len(payload)} bytes)")


if __name__ == "__main__":
    main()
