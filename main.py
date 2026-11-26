# Write the One-Line Office Jokes contest entry.
import os
from pathlib import Path

TEXT = "I declined a meeting with no agenda. The next invite had an agenda: why I declined."


def main() -> None:
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes((TEXT + "\n").encode("utf-8"))
    print(len(TEXT))


if __name__ == "__main__":
    main()
