
/*
 * Combination lock: it only opens when all eight switches are right.
 *
 * Copyright (c) 2026 Thomas McDonagh
 * SPDX-License-Identifier: Apache-2.0
 */

`default_nettype none

module tt_um_tmcdonagh_combination_lock (
    input  wire [7:0] ui_in,    // Dedicated inputs: the switches
    output wire [7:0] uo_out,   // Dedicated outputs: the 7-segment display
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

  // ==========================================================================
  // Your secret code: 1 is on, 0 is off, and the first digit is switch 1.
  // Change it, then commit.
  localparam [7:0] CODE = 8'b1010_0110;
  // ==========================================================================

  // Verilog counts bits from the right, but switch 1 is on the left.
  // This puts the switches in the order you see them, so they can be compared with the code.
  wire [7:0] switches = {
    ui_in[0], ui_in[1], ui_in[2], ui_in[3], ui_in[4], ui_in[5], ui_in[6], ui_in[7]
  };

  // The whole lock. This becomes one big AND gate, with a NOT gate for every 0 in the code.
  wire open = (switches == CODE);

  // The dot is the lock's output: it is on only when the lock is open.
  assign uo_out[7] = open;

  // An open lock also shows an O on the display. Each 1 lights a segment: g, f, e, d, c, b, a.
  assign uo_out[6:0] = open ? 7'b0111111 : 7'b0000000;

  // The bidirectional pins aren't used. There is nothing to remember, so there is no clock.
  assign uio_out = 0;
  assign uio_oe = 0;
  wire _unused = &{ena, clk, rst_n, uio_in, 1'b0};

endmodule
