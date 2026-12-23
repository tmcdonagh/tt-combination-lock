## How it works

The eight inputs are compared with a constant. If all of them match, the output goes high. The constant is wired into the gates, and there is no clock.

## How to test

Set the switches to the code in `src/project.v`. The first digit of the code is `ui[0]`. The display shows an O and the dot (`uo[7]`) goes high. With any other setting, all outputs are low.

## External hardware

None. It uses the switches and the 7-segment display on the board.
