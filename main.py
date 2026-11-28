#!/usr/bin/env python3
"""Entry program for the Sum 28 Round 1 broadsheet.

Copies the pre-rendered entry.png (1024x1024, built by draw.py) into the
output directory, byte for byte. Uses only the Python standard library.
"""
import os
import shutil
import sys
import tempfile


def output_dir():
    """Directory named by MAKEFUN_OUTPUT_DIR, or ./output by default."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    # Clear what is inside the output directory, never the directory itself.
    for name in os.listdir(dest_dir):
        path = os.path.join(dest_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    dest = os.path.join(dest_dir, "entry.png")
    fd, tmp = tempfile.mkstemp(dir=dest_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as out:
            with open(source, "rb") as src:
                shutil.copyfileobj(src, out, length=1024 * 1024)
        os.replace(tmp, dest)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    # Confirm the copy is complete: same byte count as the source.
    if os.path.getsize(dest) != os.path.getsize(source):
        print("entry.png copy size mismatch", file=sys.stderr)
        return 1
    print("wrote", dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
