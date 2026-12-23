# SPDX-License-Identifier: Apache-2.0
"""Checks this exact design: only your code opens the lock. Run with: make strict"""

import cocotb

from board import display, flip, start, ticks
from check_code import read_code

OPEN = 0b1_0111111  # the dot and an O


@cocotb.test()
async def only_the_code_opens_it(dut):
    code = read_code()
    await start(dut)
    opened = []
    for settings in range(256):
        positions = f"{settings:08b}"  # switch 1 first, like the code
        flip(dut, sum(1 << i for i, position in enumerate(positions) if position == "1"))
        await ticks(dut, 1)
        if display(dut) == OPEN:
            opened.append(positions)
        else:
            assert display(dut) == 0, "A closed lock should be dark"
    assert opened == [code]
    assert dut.uio_oe.value == 0
