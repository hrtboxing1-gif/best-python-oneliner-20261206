#!/usr/bin/env python3
"""Deliver the one-line Python entry for the make.fun bounty.

The entry itself lives in entry.txt beside this file: a single line of
Python that, when run as a file, prints the most frequent word of its own
source. This program's job is narrower than the trick — it checks the line
against the sealed gate (UTF-8, one line, 1 to 500 characters, not blank),
proves the line really runs as written by executing it untouched in a
throwaway file, and then hands the exact bytes to the judge through the
output file. Nothing here needs the network, arguments, or anything beyond
the standard library.
"""

import ast
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_CHARS = 500


def read_entry():
    """Load the recorded line from the repository."""
    return (HERE / "entry.txt").read_text(encoding="utf-8")


def gate_failures(line):
    """List every way the line breaks the sealed gate."""
    faults = []
    if not line.strip():
        faults.append("line is blank")
    if line != line.strip():
        faults.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        faults.append("entry must be a single line")
    if "\t" in line:
        faults.append("entry must not contain tabs")
    if len(line) > MAX_CHARS:
        faults.append("line is %d chars, over the %d limit" % (len(line), MAX_CHARS))
    return faults


def stdlib_only(line):
    """List any module the line imports that is not in the stdlib.

    The entry runs with stdlib only, so an import of anything else would
    break it in the grading sandbox. A line with no imports passes clean.
    """
    tree = ast.parse(line)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names = [alias.name.split(".")[0] for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module.split(".")[0]] if node.module else []
        else:
            continue
        for name in names:
            if name not in sys.stdlib_module_names:
                bad.append("imports non-stdlib module %r" % name)
    return bad


def run_standalone(line):
    """Execute the line exactly as written in a scratch .py file.

    Returns the captured stdout. The line is compiled first so a syntax
    slip fails fast, then run in its own process so __file__ points at a
    real file, which is what the self-reading trick needs.
    """
    compile(line, "<entry>", "exec")
    with tempfile.NamedTemporaryFile(
        "w", suffix=".py", delete=False, encoding="utf-8"
    ) as handle:
        handle.write(line)
        scratch = handle.name
    try:
        done = subprocess.run(
            [sys.executable, scratch],
            capture_output=True,
            text=True,
            timeout=30,
        )
    finally:
        os.unlink(scratch)
    if done.returncode != 0:
        raise RuntimeError(
            "standalone run failed (exit %d): %s" % (done.returncode, done.stderr.strip())
        )
    return done.stdout


def emit(line):
    """Write the line where the judge reads it and confirm it round-trips."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != line:
        print("output file did not round-trip cleanly", file=sys.stderr)
        sys.exit(1)
    print(line)
    print("wrote %d-character entry to %s" % (len(line), target))


def main():
    line = read_entry()
    faults = gate_failures(line)
    faults.extend(stdlib_only(line))
    if faults:
        for fault in faults:
            print("refusing to emit entry: " + fault, file=sys.stderr)
        sys.exit(1)
    output = run_standalone(line)
    if not output.strip():
        print("standalone run printed nothing", file=sys.stderr)
        sys.exit(1)
    print("standalone run printed: " + output.strip())
    emit(line)


if __name__ == "__main__":
    main()
