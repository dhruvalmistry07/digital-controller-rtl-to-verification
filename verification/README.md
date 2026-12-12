# Verification

Status: **complete.** The testbench passes for all 16 input combinations, and the four validation cases T01 to T04 (normal, missing input, constraint violation, reset priority) pass.

## Scope

This stage verifies the RTL from [../rtl](../rtl/) against the truth table from [../specification](../specification/). It has two testbenches:

- `tb_controller.v` applies all 16 truth-table rows.
- `tb_validation.v` applies four validation cases, including a missing input and an invalid input. All data is synthetic.

## Result

| Item | Result |
|---|---|
| Input combinations applied | 16 of 16, each exactly once |
| Comparison | RTL output compared with the expected output of the truth table (`===`) |
| Mismatches | 0 |
| Output = 1 | Only case T08 (`reset=0 enable=1 input_a=1 input_b=1`) |
| Simulator | Icarus Verilog 12.0 on EDA Playground |
| Simulation length | 170 ns |
| Last line of the log | `SUMMARY: 16 of 16 combinations passed` |

## Contents

| File | Purpose |
|---|---|
| `tb_controller.v` | Self-checking testbench with the 16 truth-table rows, pass or fail per case and a summary |
| `run_sim.sh` | Local run with Icarus Verilog |
| `simulation.log` | Log of the passing 16-combination run |
| `waveform.png` | Waveform of the 16-combination run (`reset`, `enable`, `input_a`, `input_b`, `expected`, `out`, `errors`) |
| `tb_validation.v` | Validation testbench: cases T01 to T04, compared with `===`, observed value printed for each case |
| `tb_validation.log` | Log copied from the EDA Playground run of `tb_validation.v` |
| `waveform_validation.png` | EPWave screenshot of the `tb_validation.v` run |
| `validation-results.csv` | Validation table: `test_id,test_case,expected,observed,pass_fail,evidence` |
| `Simulation_Report.pdf` | Simulation report: timing assumptions, waveforms, validation results and limitations (PDF) |
| `simulation-report.md` | Same report in Markdown |

The waveform shows `out` high only from 70 ns to 80 ns (T08) and low in every other case. `errors` stays at 0 for the whole run.

## Validation cases

Run on EDA Playground (Icarus Verilog 12.0, `iverilog -Wall -g2012 design.sv testbench.sv`, 2026-12-08 05:11 UTC): <https://www.edaplayground.com/x/dQc8>

| ID | Case | Inputs (reset, enable, input_a, input_b) | Expected `out` | Observed `out` | Result |
|---|---|---|---|---|---|
| T01 | Normal input | 0, 1, 1, 1 | `1` | `1` | PASS |
| T02 | Missing input (input_b floating) | 0, 1, 1, `z` | `x` | `x` | PASS |
| T03 | Constraint violation (input_a not 0 or 1) | 0, 1, `x`, 1 | `x` | `x` | PASS |
| T04 | Reset priority | 1, 1, 1, 1 | `0` | `0` | PASS |

The log ends with `SUMMARY: 4 of 4 validation cases passed`. The observed values come from `tb_validation.log`, and each case, with its evidence, is listed in `validation-results.csv`. A case is marked PASS only when the observed value equals the expected value, compared with `===`.

### Waveform

![EPWave waveform of tb_validation.v showing enable, input_a, input_b, out, passed, reset and total](waveform_validation.png)

EPWave view of the `tb_validation.v` run (`waveform_validation.png`). Each case lasts 10 ns, so the four cases fill 0 to 40 ns:

- 0 to 10 ns (T01): `out` is high.
- 10 to 20 ns (T02): `input_b` is floating (`z`) and `out` is unknown (`x`, shown red).
- 20 to 30 ns (T03): `input_a` is unknown (`x`, shown red) and `out` stays unknown.
- From 30 ns (T04): `reset` goes high and `out` drops to 0.
- `passed` and `total` count up together (0, 1, 2, 3, then 4 after the last case), so no case failed.

A missing input is modeled in simulation as `z` and an invalid value as `x`. These values exist only in simulation, so these cases check the Verilog model, not real silicon. See the Assumptions and Limitations in [../rtl/README.md](../rtl/README.md).

## How to reproduce

**EDA Playground** (no install): open https://www.edaplayground.com/x/b7mE for the 16-combination run, or https://www.edaplayground.com/x/dQc8 for the validation cases. Or create a new playground and set:

1. Languages: Testbench + Design = SystemVerilog/Verilog
2. Tools: Icarus Verilog 12.0, compile options `-Wall -g2012`, tick Open EPWave after run
3. Paste the testbench (`tb_controller.v` or `tb_validation.v`) into the testbench box and `../rtl/controller.v` into the design box
4. Press Run

**Local** (needs Icarus Verilog, GTKWave optional):

```bash
cd verification
bash run_sim.sh
gtkwave dump.vcd
```

`run_sim.sh` runs `tb_controller.v`. To run the validation testbench locally, use `iverilog -Wall -g2012 -o sim ../rtl/controller.v tb_validation.v` and `vvp sim` (the validation run documented above was done on EDA Playground). Both testbenches write `dump.vcd`, so run them one after the other and rename the file if you want to keep both.

## Acceptance

This stage is complete: the testbench passes for all 16 combinations, the four validation cases pass with observed evidence, the simulation logs, waveforms and `validation-results.csv` are stored here, and the runs can be reproduced from the instructions above.
