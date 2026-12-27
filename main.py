"""Copy the finished standoff picture to wherever the grader reads it."""

import os
import shutil


def destinations():
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    for folder in (env_dir, "/output", "./output"):
        if folder and folder not in seen:
            seen.append(folder)
    return seen


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source) or os.path.getsize(source) == 0:
        raise SystemExit("entry.png is missing or empty beside main.py")
    written = 0
    for folder in destinations():
        try:
            os.makedirs(folder, exist_ok=True)
            shutil.copyfile(source, os.path.join(folder, "entry.png"))
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.png anywhere")


if __name__ == "__main__":
    main()
