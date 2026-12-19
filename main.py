"""Write the meeting-excuse entry text for the make.fun judge."""

import pathlib

ENTRY = (
    "Sorry, I prepared so hard I attended yesterday "
    "in my head and celebrated too early."
)


def write_entry(target="/output/entry.txt"):
    path = pathlib.Path(target)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    return path


if __name__ == "__main__":
    write_entry()
