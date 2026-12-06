"""Copy the built newspaper image to the output directory.

The image is shipped in this repository as entry.png; the program only
copies it, so both runs write byte-identical output with no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    shutil.copyfile(
        os.path.join(HERE, "entry.png"),
        os.path.join(outdir, "entry.png"),
    )


if __name__ == "__main__":
    main()

# entry: The Sunday Dispatch, Sunday 6 December 2026, Akun 2.
