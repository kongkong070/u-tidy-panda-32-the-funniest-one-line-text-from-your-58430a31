"""Alarm-clock text after the fifth snooze.

The joke leans on concrete morning detail the brief rewards: last
night's optimistic promise, the blanket that will not let go, and the
meeting that is quietly getting closer while its owner negotiates.
"""

import os
import shutil

LINE = (
    "Snooze five. Last night: '6 a.m., new me.' Now you're losing "
    "a custody battle with your blanket while your 9 a.m. starts "
    "without you."
)


def output_dir() -> str:
    """Where the grader expects the entry, overridable for local runs."""
    return os.environ.get("OUTPUT_DIR", "/output")


def clear_children(directory: str) -> None:
    """Empty a directory without removing the directory itself.

    The grader bind-mounts the output directory, so deleting it would
    fail; only its children are safe to remove.
    """
    os.makedirs(directory, exist_ok=True)
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 139, f"entry is {len(LINE)} characters"
    directory = output_dir()
    clear_children(directory)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
