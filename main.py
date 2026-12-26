import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(os.getcwd(), "output"))
    targets.append(os.path.join(HERE, "output"))
    written = 0
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            shutil.copyfile(SRC, os.path.join(target, "entry.png"))
            written += 1
        except OSError:
            pass
    if written == 0:
        raise SystemExit("could not write entry.png anywhere")


if __name__ == "__main__":
    main()
