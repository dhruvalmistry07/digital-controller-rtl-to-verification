# Verilog RTL

Status: **complete.** The module is in [controller.v](controller.v) and passes the verification stage for all 16 input combinations. It also passes the four validation cases T01 to T04 (see [Validation cases](#validation-cases)).

Task 02 (Write Verilog), SWYNEX Technologies VLSI Design Internship. All data used in this project is synthetic (a fictional practice case).

## Scope

This stage implements the controller defined in [../specification](../specification/) as a synthesizable Verilog module.

Reference behaviour (from the specification):

```
output = (NOT reset) AND enable AND input_a AND input_b
```

## Module

| Port | Direction | Width | Description |
|---|---|---|---|
| `reset` | Input | 1 bit | Active-high, highest priority, forces `out` to 0 |
| `enable` | Input | 1 bit | Gates the function: `out` is 0 whenever enable is 0 |
| `input_a` | Input | 1 bit | Data input a |
| `input_b` | Input | 1 bit | Data input b |
| `out` | Output | 1 bit | 1 only when reset = 0, enable = 1, input_a = 1 and input_b = 1 |

## Design notes

- Purely combinational: one continuous assignment, no clock and no internal state.
- The specification calls the output `output`. That word is a reserved keyword in Verilog, so the port is named `out`.
- Reset is active-high and takes priority over every other input.
- Only synthesizable constructs are used (`assign` with bitwise operators). Synthesis itself was not run for this submission.

## Files

| File | Purpose |
|---|---|
| `rtl/controller.v` | The design (this task's Verilog source). |
| `verification/tb_controller.v` | Self-checking testbench: all 16 input combinations from the truth table. |
| `verification/tb_validation.v` | Validation testbench: normal, missing input, constraint violation and reset priority cases. |
| `specification/data/original/practice-data.csv` | Original supplied input (16 records, 6 fields). Not edited. |
| `specification/data/original/data-dictionary.csv` | Field descriptions for the input file. |
| `specification/data/working/truth_table.csv` | Working copy of the input used as the reference truth table. |
| `verification/validation-results.csv` | Validation table in the format `test_id,test_case,expected,observed,pass_fail,evidence`. |
| `verification/tb_validation.log` | Log text copied from the EDA Playground run of `tb_validation.v` (observed evidence). |
| `verification/waveform_validation.png` | EPWave screenshot of the same run. |

## Tools

| Tool | Detail |
|---|---|
| Simulator | Icarus Verilog 12.0, run on EDA Playground |
| Compile options | `-Wall -g2012` |
| Waveform | `dump.vcd` written by the testbench, viewed with EPWave (EDA Playground) |
| Language | Plain Verilog (no SystemVerilog constructs are used in the design or in the testbenches) |

## Steps to reproduce (EDA Playground)

1. Open a saved playground (or open <https://www.edaplayground.com> and build it by hand with steps 2 to 5):
   - Task 1, all 16 input combinations (`tb_controller.v`): <https://www.edaplayground.com/x/b7mE>
   - Task 02, validation cases T01 to T04 (`tb_validation.v`): <https://www.edaplayground.com/x/dQc8>
   Each playground holds `controller.v` as the design and its own testbench.
2. Under **Tools & Simulators**, choose **Icarus Verilog 12.0**. In the compile options box, enter `-Wall -g2012`. Tick **Open EPWave after run**.
3. Paste the full text of `rtl/controller.v` into the **design** pane (right side).
4. Paste the full text of `verification/tb_controller.v` into the **testbench** pane (left side) and press **Run**.
   The Log should end with all 16 combinations passing (normal case).
5. Replace the testbench pane with the full text of `verification/tb_validation.v` and press **Run** again.
   The Log shows a table with the expected and observed value for each case T01 to T04, followed by a `SUMMARY:` line.
6. Copy the Log text into a file (for example `verification/tb_validation.log`) and take a screenshot of the EPWave window (`verification/waveform_validation.png`).
7. Fill `verification/validation-results.csv` using only the values that appear in the Log.

Local alternative (the same commands, not run by the author for this submission):

```bash
iverilog -Wall -g2012 -o sim rtl/controller.v verification/tb_validation.v
vvp sim
```

Both testbenches write `dump.vcd`. If you run both locally, run them from different folders or rename the file so one does not overwrite the other.

## Original-to-output workflow

```
practice-data.csv          (original input, 16 records, kept unchanged)
        |
        v
truth_table.csv            (working copy: reset, enable, input_a, input_b, expected_output)
        |
        v
controller.v               (Verilog implementation of the function)
        |
        +--> tb_controller.v  : 16 of 16 combinations compared with the truth table
        |
        +--> tb_validation.v  : cases T01 to T04 (normal, missing, invalid, reset priority)
                    |
                    v
            Log text + dump.vcd waveform  (observed evidence)
                    |
                    v
            validation-results.csv   (expected, observed, pass_fail, evidence)
```

## Validation cases

| ID | Case | Inputs (reset, enable, input_a, input_b) | Expected `out` |
|---|---|---|---|
| T01 | Normal input | 0, 1, 1, 1 | `1` |
| T02 | Missing input | 0, 1, 1, `z` (input_b floating) | `x` |
| T03 | Constraint violation | 0, 1, `x`, 1 (input_a is not 0 or 1) | `x` |
| T04 | Reset priority | 1, 1, 1, 1 | `0` |

### Observed results

Run on EDA Playground (validation cases, Task 02): <https://www.edaplayground.com/x/dQc8>

The 16-combination run (Task 1) is at <https://www.edaplayground.com/x/b7mE>.

Copied from `verification/tb_validation.log` (EDA Playground, Icarus Verilog 12.0,
`iverilog -Wall -g2012 design.sv testbench.sv`, run on 2026-12-08 05:11 UTC):

| ID | Case | Expected | Observed | Result |
|---|---|---|---|---|
| T01 | Normal input | `1` | `1` | PASS |
| T02 | Missing input (`z`) | `x` | `x` | PASS |
| T03 | Constraint violation (`x`) | `x` | `x` | PASS |
| T04 | Reset priority | `0` | `0` | PASS |

![EPWave waveform of tb_validation.v](../verification/waveform_validation.png)

Waveform of the same run (`verification/waveform_validation.png`): `out` is high in T01, unknown (`x`) in T02 and T03, and 0 in T04 when `reset` goes high at 30 ns.

The log ends with `SUMMARY: 4 of 4 validation cases passed`. A case is marked
PASS only when the observed value in the log equals the expected value,
compared with `===`. The same values, with the evidence for each case, are in
`verification/validation-results.csv`.

## Assumptions

- All inputs are single-bit signals and must be `0` or `1` (the documented constraint).
- `reset` is active-high and has priority over every other input.
- A missing or empty input (a blank field in the data) is modeled in simulation as a floating input, value `z`. It is not silently replaced by 0 or 1.
- An invalid input value (not 0 or 1) is modeled as the unknown value `x`.
- The design is purely combinational. There is no clock, no register and no state.
- All input data is synthetic and has no connection to a real client or system. `practice-data.csv` is the supplied practice input and is not modified.
- The tool settings are the ones listed in the Tools section. Results from another simulator or version may print differently.

## Limitations

- The ports are 1 bit wide, so the value `2` used as an out-of-range input in Task 1 cannot be applied to this module. Out-of-range input is tested here with `x` instead.
- A missing input is modeled as `z` and an invalid value as `x`. These values exist only in simulation. Real hardware does not have `z` or `x` inputs on a plain logic gate, so these tests check how the Verilog model behaves, not how silicon behaves.
- The module does not detect or flag an invalid input. When an input is `z` or `x`, `out` becomes `x` unless the result is already decided by another input (for example `reset = 1` forces `out = 0`).
- The design is combinational and has no timing, no clock and no delay model. Timing checks are out of scope.
- Synthesis, area, power and gate-level simulation were not run.
- The validation set has four cases. It is not an exhaustive check of every `0`, `1`, `x` and `z` combination.

## Acceptance

This stage is complete: the module is in this folder and the verification stage shows that its output matches the specification truth table for all 16 input combinations (see [../verification](../verification/)). The validation cases T01 to T04 and their observed evidence are in `verification/validation-results.csv`.
