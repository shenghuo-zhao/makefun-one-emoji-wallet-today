"""Write the one-emoji entry for make.fun's One Emoji for Your Wallet Today."""

import os
from pathlib import Path

EMOJI = "🪫"


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        output = output_dir / "entry.txt"
        output.write_text(EMOJI + "\n", encoding="utf-8")
    except OSError:
        output = Path(__file__).resolve().parent / "output" / "entry.txt"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(EMOJI + "\n", encoding="utf-8")
    print(EMOJI)


if __name__ == "__main__":
    main()
