"""The cat's excuse for knocking it over, told in the cat's voice."""

import os
from pathlib import Path

EXCUSE = (
    "I didn't knock it over, I promoted it to the floor — gravity "
    "signed the paperwork, I merely witnessed the ceremony."
)


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
