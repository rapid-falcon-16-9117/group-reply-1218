"""The one reply that stops a heated group chat."""

import os
import pathlib

MESSAGE = (
    "Quick vote: is this fight about the restaurant, or are we still "
    "relitigating Christmas 2019 and the burnt turkey?"
)


def main() -> None:
    assert len(MESSAGE.split()) <= 25, "group-chat reply must fit in 25 words"
    destination = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    destination.mkdir(parents=True, exist_ok=True)
    destination.joinpath("entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
