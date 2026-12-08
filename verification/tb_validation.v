// -----------------------------------------------------------------------------
// tb_validation.v
// Validation testbench for rtl/controller.v  (Task 02, SWYNEX VLSI internship)
// All stimulus is synthetic. Plain Verilog, written for Icarus Verilog 12.0
// (compile options -Wall -g2012) on EDA Playground.
//
// Cases
//   T01 Normal input         reset=0 enable=1 input_a=1 input_b=1   expect out=1
//   T02 Missing input        input_b floating (z), others 0/1/1      expect out=x
//   T03 Constraint violation input_a = x (not 0 or 1), others 0/1/_1 expect out=x
//   T04 Reset priority       reset=1 enable=1 input_a=1 input_b=1   expect out=0
//
// Each result is compared with === (case equality), so x and z are compared
// exactly and never treated as "equal by accident". The observed value of
// out is printed for every case. A case is PASS only if out === expected.
// -----------------------------------------------------------------------------
`timescale 1ns/1ps

module tb_validation;

    reg  reset, enable, input_a, input_b;
    wire out;

    integer passed;
    integer total;

    controller dut (
        .reset   (reset),
        .enable  (enable),
        .input_a (input_a),
        .input_b (input_b),
        .out     (out)
    );

    // Apply one set of inputs, wait, compare out with expected using ===,
    // print the rest of the table row (the row label is printed by the caller).
    task check;
        input r;
        input e;
        input a;
        input b;
        input exp;
        begin
            reset   = r;
            enable  = e;
            input_a = a;
            input_b = b;
            #10;
            total = total + 1;
            if (out === exp) begin
                passed = passed + 1;
                $display("  %b     %b      %b       %b     |    %b        %b     | PASS",
                         reset, enable, input_a, input_b, exp, out);
            end else begin
                $display("  %b     %b      %b       %b     |    %b        %b     | FAIL",
                         reset, enable, input_a, input_b, exp, out);
            end
        end
    endtask

    initial begin
        $dumpfile("dump.vcd");
        $dumpvars(0, tb_validation);

        passed = 0;
        total  = 0;

        $display("==============================================================");
        $display(" tb_validation : controller validation cases (synthetic data)");
        $display(" out = (~reset) & enable & input_a & input_b");
        $display("==============================================================");
        $display(" ID   Case                  reset enable input_a input_b | expected observed | result");
        $display("--------------------------------------------------------------");

        $write(" T01  Normal input          ");
        check(1'b0, 1'b1, 1'b1, 1'b1, 1'b1);

        $write(" T02  Missing input (z)     ");
        check(1'b0, 1'b1, 1'b1, 1'bz, 1'bx);

        $write(" T03  Constraint violation  ");
        check(1'b0, 1'b1, 1'bx, 1'b1, 1'bx);

        $write(" T04  Reset priority        ");
        check(1'b1, 1'b1, 1'b1, 1'b1, 1'b0);

        $display("--------------------------------------------------------------");
        if (passed == total)
            $display("SUMMARY: %0d of %0d validation cases passed", passed, total);
        else
            $display("SUMMARY: %0d of %0d validation cases passed (%0d FAILED)",
                     passed, total, total - passed);
        $display("==============================================================");
        $finish;
    end

endmodule
