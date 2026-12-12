# Simulation Report: Digital Controller

RTL simulation of a four-input digital controller: timing assumptions, waveforms and validation results.
All data is synthetic. This is a simulation report only. No physical signoff was done.

## 1. What was simulated

| Item | Detail |
|---|---|
| Design under test | `rtl/controller.v`, a 4-input combinational controller |
| Function | `out = (NOT reset) AND enable AND input_a AND input_b` |
| Input data | `specification/data/original/practice-data.csv` (16 records, 6 fields, not edited) |
| Reference truth table | `specification/data/working/truth_table.csv` |

## 2. Tools and steps

| Tool | Detail |
|---|---|
| Simulator | Icarus Verilog 12.0 on EDA Playground |
| Compile and run | `iverilog -Wall -g2012 design.sv testbench.sv && vvp a.out` |
| Waveform | `dump.vcd` written by the testbench, viewed in EPWave |
| Language | Plain Verilog |

Steps (full instructions are in [README.md](README.md)):

1. Paste `rtl/controller.v` into the design pane and a testbench into the testbench pane.
2. Choose Icarus Verilog 12.0, set compile options `-Wall -g2012`, tick **Open EPWave after run**, press **Run**.
3. Copy the Log into a `.log` file. In EPWave press **Get Signals**, append all signals and take a screenshot.
4. Compare the observed `out` with the expected value (the testbenches do this with `===`) and record the result in `validation-results.csv`.

Original-to-output workflow:

```
practice-data.csv -> truth_table.csv -> controller.v -> tb_controller.v   -> simulation.log, waveform.png
                                                     -> tb_validation.v   -> tb_validation.log, waveform_validation.png
                                                                          -> validation-results.csv
```

## 3. Timing assumptions

These are simulation assumptions. They are not measured hardware delays.

| Assumption | Detail |
|---|---|
| Time unit | `` `timescale 1ns/1ps `` in the design and both testbenches |
| Propagation delay | None. `out` is a continuous assignment with no `#delay`, so in simulation it changes in the same time step as its inputs |
| Clock | None. The design is purely combinational, so there is no clock, setup time, hold time or clock-to-output delay |
| Stimulus spacing | Each test vector is applied, then the testbench waits 10 ns before it compares `out` with the expected value. The 10 ns is a testbench choice, not a design requirement |
| Run length, 16 combinations | 170 ns. The log shows `$finish called at 170000 (1ps)`. Case Tn lasts from (n-1) x 10 ns to n x 10 ns |
| Run length, validation cases | 40 ns. The log shows `$finish called at 40000 (1ps)`. Cases T01 to T04 last 10 ns each |
| Gate or wire delay | Not modeled. No synthesis, no SDF file, no gate-level simulation |

## 4. Waveforms

### 4.1 All 16 input combinations (`waveform.png`)

Signals shown: `reset`, `enable`, `input_a`, `input_b`, `expected`, `out`, `errors`, `i`.

- Time axis: 0 to 170,000 ps (170 ns).
- `out` is high only from 70 ns to 80 ns (case T08: reset 0, enable 1, input_a 1, input_b 1). It is low in every other case.
- `expected` is high in the same window, so `out` and `expected` match.
- `reset` goes high at 80 ns (case T09). From then on `out` stays 0.
- `errors` stays at 0 for the whole run.
- `i` counts the cases from 0 to 16 (hex 10).

![EPWave waveform of the 16-combination run](waveform.png)

### 4.2 Validation cases (`waveform_validation.png`)

Signals shown: `enable`, `input_a`, `input_b`, `out`, `passed`, `reset`, `total`.

| Time | Case | What the waveform shows |
|---|---|---|
| 0 to 10 ns | T01 normal input | All inputs valid, `out` is 1 |
| 10 to 20 ns | T02 missing input | `input_b` is floating (`z`), `out` is unknown (`x`, shown red) |
| 20 to 30 ns | T03 constraint violation | `input_a` is `x` (shown red), `out` stays `x` |
| 30 to 40 ns | T04 reset priority | `reset` goes high, `out` drops to 0 |

`passed` and `total` both count 0, 1, 2, 3 at 0, 10, 20 and 30 ns and reach 4 at the end of the run, so no case failed.

## 5. Results and validation cases

Observed values are copied from `tb_validation.log` (run on 2026-12-12). The same four cases were also run on 2026-12-08 with the same results.

| ID | Case | Inputs (reset, enable, input_a, input_b) | Expected `out` | Observed `out` | Result | Evidence |
|---|---|---|---|---|---|---|
| T01 | Normal input | 0, 1, 1, 1 | `1` | `1` | PASS | `tb_validation.log`, `waveform_validation.png` |
| T02 | Missing input | 0, 1, 1, `z` | `x` | `x` | PASS | `tb_validation.log`, `waveform_validation.png` |
| T03 | Constraint violation | 0, 1, `x`, 1 | `x` | `x` | PASS | `tb_validation.log`, `waveform_validation.png` |
| T04 | Reset priority | 1, 1, 1, 1 | `0` | `0` | PASS | `tb_validation.log`, `waveform_validation.png` |
| T05 | Regression, all rows of practice-data.csv | 16 combinations | 16 of 16 match | 16 of 16 passed | PASS | `simulation.log`, `waveform.png` |

Log excerpt (`tb_validation.log`):

```
 ID   Case                  reset enable input_a input_b | expected observed | result
--------------------------------------------------------------
 T01  Normal input            0     1      1       1     |    1        1     | PASS
 T02  Missing input (z)       0     1      1       z     |    x        x     | PASS
 T03  Constraint violation    0     1      x       1     |    x        x     | PASS
 T04  Reset priority          1     1      1       1     |    0        0     | PASS
--------------------------------------------------------------
SUMMARY: 4 of 4 validation cases passed
```

A case is PASS only when the observed value in the log equals the expected value, compared with `===`.

## 6. Limitations

- This is a functional (RTL) simulation. There is no synthesis, static timing analysis, gate-level simulation or physical signoff, so no real delay, frequency or area figure is claimed.
- The design has no clock, so clock-related timing (setup, hold, maximum frequency) does not apply.
- `z` (missing input) and `x` (invalid value) exist only in simulation. Real logic gates do not have `z` or `x` inputs, so T02 and T03 test the Verilog model, not silicon.
- The ports are 1 bit wide, so an out-of-range value such as `2` cannot be applied here. `x` is used instead.
- The module does not flag an invalid input. When an input is `z` or `x`, `out` becomes `x` unless another input already decides the result (for example `reset = 1` forces `out = 0`).
- The 16 rows in `tb_controller.v` are a typed copy of `practice-data.csv`. The testbench does not read the CSV file.
- The validation set has four cases. It does not cover every combination of `0`, `1`, `x` and `z`.
- The waveform images are screenshots of EPWave and are included as evidence next to the logs.

## 7. Files

| File | Purpose |
|---|---|
| `rtl/controller.v` | Design under test |
| `verification/tb_controller.v` | Testbench, 16 combinations |
| `verification/tb_validation.v` | Testbench, validation cases T01 to T04 |
| `verification/simulation.log` | Log of the 16-combination run |
| `verification/tb_validation.log` | Log of the validation run |
| `verification/waveform.png` | Waveform of the 16-combination run |
| `verification/waveform_validation.png` | Waveform of the validation run |
| `verification/validation-results.csv` | Validation table (expected, observed, result, evidence) |

Playgrounds: <https://www.edaplayground.com/x/b7mE> (16 combinations), <https://www.edaplayground.com/x/dQc8> (validation cases).