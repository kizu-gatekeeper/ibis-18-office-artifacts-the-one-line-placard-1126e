"""Write one museum placard to the make.fun output directory."""

import os

LINE = "Stapler, circa 1998. Believed to hold the office together; in truth, it has jammed every treaty ever signed at this desk — including the peace treaty with the printer."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
