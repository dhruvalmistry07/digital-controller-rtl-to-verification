// -----------------------------------------------------------------------------
// tb_controller.v
// Self-checking testbench. Applies all 16 input combinations of the
// specification truth table (specification/data/working/truth_table.csv) and
// compares the RTL output with the expected output.
// Runs in EDA Playground (Icarus Verilog 12.0) or locally (see run_sim.sh).
// -----------------------------------------------------------------------------
`timescale 1ns/1ps

module tb_controller;

    reg  reset, enable, input_a, input_b;
    wire out;

    reg [4:0] vectors [0:15];   // {reset, enable, input_a, input_b, expected}
    integer   i, errors;
    reg       expected;

    controller dut (
        .reset   (reset),
        .enable  (enable),
        .input_a (input_a),
        .input_b (input_b),
        .out     (out)
    );

    initial begin
        $dumpfile("dump.vcd");
        $dumpvars(0, tb_controller);

        vectors[0]  = 5'b00000;
        vectors[1]  = 5'b00010;
        vectors[2]  = 5'b00100;
        vectors[3]  = 5'b00110;
        vectors[4]  = 5'b01000;
        vectors[5]  = 5'b01010;
        vectors[6]  = 5'b01100;
        vectors[7]  = 5'b01111;
        vectors[8]  = 5'b10000;
        vectors[9]  = 5'b10010;
        vectors[10] = 5'b10100;
        vectors[11] = 5'b10110;
        vectors[12] = 5'b11000;
        vectors[13] = 5'b11010;
        vectors[14] = 5'b11100;
        vectors[15] = 5'b11110;
        errors = 0;

        $display("==============================================================");
        $display(" Controller verification : out = ~reset & enable & a & b");
        $display("==============================================================");
        $display(" Case | reset | enable | input_a | input_b | out | exp  | Result");
        $display("--------------------------------------------------------------");

        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b, expected} = vectors[i];
            #10;
            if (out === expected)
                $display("  T%02d |   %b   |   %b    |    %b    |    %b    |  %b  |  %b   | PASS",
                         i + 1, reset, enable, input_a, input_b, out, expected);
            else begin
                $display("  T%02d |   %b   |   %b    |    %b    |    %b    |  %b  |  %b   | FAIL",
                         i + 1, reset, enable, input_a, input_b, out, expected);
                errors = errors + 1;
            end
        end

        $display("--------------------------------------------------------------");
        if (errors == 0)
            $display("SUMMARY: 16 of 16 combinations passed");
        else
            $display("SUMMARY: %0d of 16 combinations FAILED", errors);

        #10;
        $finish;
    end

endmodule
