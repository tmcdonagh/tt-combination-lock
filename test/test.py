# SPDX-License-Identifier: Apache-2.0
"""What GitHub checks on every push: the lock isn't simply always open.

This test doesn't look for a particular code, so it keeps passing when you change yours.
"make strict" checks this design exactly as it was written.
"""

import cocotb

from board import display, flip, start, ticks


@cocotb.test()
async def is_locked_most_of_the_time(dut):
    await start(dut)
    opened = 0
    for switches in range(256):
        flip(dut, switches)
        await ticks(dut, 3)
        opened += display(dut) >> 7
    dut._log.info(f"{opened} of the 256 settings open the lock")
    assert opened < 128, "This lock is open more often than not"
