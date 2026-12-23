#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Checks the CODE line in src/project.v, so a typo gets a clear message within seconds."""

import re
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent / "src" / "project.v"
EXAMPLE = "localparam [7:0] CODE = 8'b1010_0110;"


class BadCode(Exception):
    def __init__(self, line, message):
        super().__init__(message)
        self.line = line
        self.message = message


def read_code(path=PROJECT):
    """The code as eight 0s and 1s, switch 1 first. Raises BadCode if it can't work."""
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    for number, line in enumerate(text.splitlines(), 1):
        found = re.match(r"\s*localparam\s*(?:\[7:0\])?\s*CODE\s*=\s*(.*)", line)
        if found:
            return check(found[1], number)
    raise BadCode(1, f"Can't find the line with your code. It should look like this: {EXAMPLE}")


def check(value, line):
    value = value.split("//")[0].strip()
    if not value.endswith(";"):
        raise BadCode(line, f"The line needs a semicolon at the end: {EXAMPLE}")
    value = value[:-1].strip()
    found = re.fullmatch(r"8'b(.*)", value)
    if not found:
        raise BadCode(line, f"Your code has to start with 8'b, for eight binary digits: {EXAMPLE}")
    digits = found[1].replace("_", "").replace(" ", "")
    if not re.fullmatch(r"[01]*", digits):
        raise BadCode(line, f"Your code can only use 0 and 1: {EXAMPLE}")
    if len(digits) != 8:
        raise BadCode(line, f"Your code has {len(digits)} digits, and it needs 8, one for each switch.")
    if digits == "00000000":
        raise BadCode(line, "With a code of only zeros the lock is open while every switch is off. Use at least one 1.")
    return digits


if __name__ == "__main__":
    try:
        print(f"Your code, from switch 1 to switch 8: {read_code()}")
    except BadCode as problem:
        # GitHub shows this next to the line in the file.
        print(f"::error file=src/project.v,line={problem.line}::{problem.message}")
        sys.exit(1)
