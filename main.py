# SPDX-License-Identifier: MIT
"""Entry point: standard library only, offline, safe-path compatible."""
import os
from pathlib import Path
import sys

# The grader uses python -P -s and starts in a different working directory.
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True

from layout import render
from raster import Canvas


def main():
    directory = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    directory.mkdir(parents=True, exist_ok=True)
    data = render(Canvas('#f4f0e5')).png()
    if len(data) > 1048576:
        raise RuntimeError('Image exceeds the competition byte limit')
    (directory / 'entry.png').write_bytes(data)


if __name__ == '__main__':
    main()
