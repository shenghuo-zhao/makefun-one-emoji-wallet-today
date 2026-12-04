from pathlib import Path

EMOJI = "🪫"


def main():
    output = Path(__file__).resolve().parent / "output" / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EMOJI + "\n", encoding="utf-8")
    print(EMOJI)


if __name__ == "__main__":
    main()
