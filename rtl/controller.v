// -----------------------------------------------------------------------------
// controller.v
// Four-input combinational digital controller.
//
// Specification (specification/README.md, docs/ASSUMPTIONS.md):
//   output = (NOT reset) AND enable AND input_a AND input_b
//
// Notes
//   * Purely combinational: no clock, no internal state.
//   * reset is active-high and has priority over every other input.
//   * enable gates the function: output is 0 whenever enable is 0.
// -----------------------------------------------------------------------------
`timescale 1ns/1ps

module controller (
    input  wire reset,    // active-high, highest priority
    input  wire enable,   // gates the function
    input  wire input_a,  // data input a
    input  wire input_b,  // data input b
    output wire out       // 1 only when reset=0, enable=1, input_a=1, input_b=1
);

    assign out = (~reset) & enable & input_a & input_b;

endmodule
