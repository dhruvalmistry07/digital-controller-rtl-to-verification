# Verification

Status: **complete.** The testbench passes for all 16 input combinations.

## Scope

This stage verifies the RTL from [../rtl](../rtl/) against the truth table from [../specification](../specification/).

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
| `simulation.log` | Log of the passing run |
| `waveform.png` | Waveform of the run (`reset`, `enable`, `input_a`, `input_b`, `expected`, `out`, `errors`) |

The waveform shows `out` high only from 70 ns to 80 ns (T08) and low in every other case. `errors` stays at 0 for the whole run.

## How to reproduce

**EDA Playground** (no install): open https://www.edaplayground.com/x/b7mE, or create a new playground and set:

1. Languages: Testbench + Design = SystemVerilog/Verilog
2. Tools: Icarus Verilog 12.0, tick Open EPWave after run
3. Paste `tb_controller.v` into the testbench box and `../rtl/controller.v` into the design box
4. Press Run

**Local** (needs Icarus Verilog, GTKWave optional):

```bash
cd verification
bash run_sim.sh
gtkwave dump.vcd
```

## Acceptance

This stage is complete: the testbench passes for all 16 combinations, the simulation log and waveform are stored here, and the run can be reproduced from the instructions above.
