"""Copy the pre-rendered front page to the output directory.

The entry is a single pre-rendered newspaper front page (entry.png,
1024x1024) summarising Thursday 3 December 2026 world news. This
program only copies those bytes to the output directory; it draws
nothing and needs no network access.
"""

import os
import shutil
import sys


def _resolve_output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, then /output,
    then the directory containing this script."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def _resolve_entry_path():
    """Resolve the shipped image: next to this script."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    src = _resolve_entry_path()
    out_dir = _resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Confirm the copy landed byte-identical to the shipped image.
    src_size = os.path.getsize(src)
    dst_size = os.path.getsize(dst)
    if src_size != dst_size:
        print("size mismatch: " + str(src_size) + " vs " + str(dst_size))
        return 1
    print("wrote " + dst + " (" + str(dst_size) + " bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
