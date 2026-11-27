#!/usr/bin/env python3
"""news-image-20261126 entry program (stdlib only).

The graded image is built at build time by gen.py (PIL) and committed
to this repository as entry.png. This program only copies that file
to the grader's output directory, so it runs with nothing but the
Python standard library: no PIL, no numpy, no network, no fonts.

Output path:
    $MAKEFUN_OUTPUT_DIR/entry.png   (default: ./out/entry.png)

The copy is verified byte-for-byte against the bundled file, and the
program exits non-zero if the source image is missing or the copy
does not match, so a silent wrong file can never pass as a success.
"""

import hashlib
import os
import shutil
import sys

# Name of the image bundled in this repository.
SOURCE_NAME = "entry.png"

# Name the grader expects in the output directory.
TARGET_NAME = "entry.png"

# Largest image the bounty gate accepts (1 MiB).
MAX_BYTES = 1048576


def repo_dir():
    """Directory holding this program file (and the bundled image)."""
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Grader output directory, or ./out when the variable is unset."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "out")


def sha256_of(path):
    """Hex SHA-256 of a file, read in bounded chunks.

    The digest is computed the same way before and after the copy,
    so the comparison in run() is a true byte-for-byte check.
    """
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def fail(message):
    """Print an error to stderr and exit non-zero."""
    print("entry: error: " + message, file=sys.stderr)
    return 1


def run():
    """Copy the bundled image to the output directory and verify it."""
    source = os.path.join(repo_dir(), SOURCE_NAME)
    target_dir = output_dir()
    target = os.path.join(target_dir, TARGET_NAME)

    if not os.path.isfile(source):
        return fail("bundled image not found: " + source)

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        return fail("bundled image is %d bytes, over the 1 MiB gate" % size)

    # The bundled image is a PNG: its first eight bytes are the PNG
    # signature. Refuse anything else rather than copying blindly.
    with open(source, "rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        return fail("bundled image is not a PNG file")

    expected = sha256_of(source)

    try:
        os.makedirs(target_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output directory: %s" % exc)

    try:
        shutil.copyfile(source, target)
    except OSError as exc:
        return fail("cannot write output image: %s" % exc)

    actual = sha256_of(target)
    if actual != expected:
        return fail("output copy does not match the bundled image")

    print("entry: wrote %s (%d bytes, sha256 %s)" % (target, size, actual))
    return 0


if __name__ == "__main__":
    sys.exit(run())
