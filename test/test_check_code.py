# SPDX-License-Identifier: Apache-2.0
"""Tests for check_code.py. Run with: pytest test_check_code.py"""

import pytest

from check_code import BadCode, read_code


def source(tmp_path, line):
    path = tmp_path / "project.v"
    path.write_text(f"module top;\n\n  {line}\nendmodule\n", encoding="utf-8")
    return path


@pytest.mark.parametrize("line, code", [
    ("localparam [7:0] CODE = 8'b1010_0110;", "10100110"),
    ("localparam [7:0] CODE = 8'b00000001;", "00000001"),
    ("localparam CODE=8'b1111_1111 ;  // easy", "11111111"),
])
def test_good_codes(tmp_path, line, code):
    assert read_code(source(tmp_path, line)) == code


@pytest.mark.parametrize("value, says", [
    ("8'b1010_0110", "semicolon"),
    ("8'b1010_0110 // no end", "semicolon"),
    ("10100110;", "8'b"),
    ("8'hA6;", "8'b"),
    ("8'b1010_011;", "7 digits"),
    ("8'b1010_01101;", "9 digits"),
    ("8'b;", "0 digits"),
    ("8'b1012_0110;", "only use 0 and 1"),
    ("8'b0000_0000;", "only zeros"),
])
def test_bad_codes(tmp_path, value, says):
    with pytest.raises(BadCode) as caught:
        read_code(source(tmp_path, f"localparam [7:0] CODE = {value}"))
    assert says in caught.value.message
    assert caught.value.line == 3


def test_missing_line(tmp_path):
    with pytest.raises(BadCode) as caught:
        read_code(source(tmp_path, "// localparam [7:0] CODE = 8'b1010_0110;"))
    assert "Can't find" in caught.value.message
