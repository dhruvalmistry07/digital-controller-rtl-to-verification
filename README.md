<div align="center">

<img src="https://raw.githubusercontent.com/dhruvalmistry07/digital-controller-rtl-to-verification/main/assets/banner.svg" alt="Digital Controller from logic specification to RTL to verification, by Dhruval Mistry" width="100%"/>

<br/>

<br/>

<br/>

<b>A four-input digital controller taken step by step from logic specification to Verilog RTL to simulation-based verification, with every stage documented, validated and reproducible.</b>

<br/><br/>

<img src="https://img.shields.io/badge/HDL-VERILOG-FF3B4E?labelColor=111827&style=for-the-badge" alt="HDL Verilog"/>
<img src="https://img.shields.io/badge/DOMAIN-DIGITAL_VLSI-FF3B4E?labelColor=111827&style=for-the-badge" alt="Domain Digital VLSI"/>
<img src="https://img.shields.io/badge/SCRIPTING-PYTHON_3-FF3B4E?labelColor=111827&style=for-the-badge" alt="Scripting Python 3"/>
<img src="https://img.shields.io/badge/FLOW-SPEC_%E2%86%92_RTL_%E2%86%92_VERIFY-FF3B4E?labelColor=111827&style=for-the-badge" alt="Design flow"/>
<br/>
<img src="https://img.shields.io/badge/Inputs-4_single--bit-FF3B4E?labelColor=111827&style=flat" alt="Inputs"/>
<img src="https://img.shields.io/badge/Outputs-1-FF3B4E?labelColor=111827&style=flat" alt="Outputs"/>
<img src="https://img.shields.io/badge/Design-Combinational-FF3B4E?labelColor=111827&style=flat" alt="Design Combinational"/>
<img src="https://img.shields.io/badge/Spec_Validation-5_of_5_passed-FF3B4E?labelColor=111827&style=flat" alt="Spec validation"/>
<img src="https://img.shields.io/badge/License-MIT-FF3B4E?labelColor=111827&style=flat" alt="License MIT"/>
<br/>

[Overview](#overview) | [At a Glance](#at-a-glance) | [Background](#background) | [Function](#function) | [Architecture](#architecture) | [Functional Description](#functional-description) | [Interface](#interface) | [How It Works](#how-it-works) | [Getting Started](#getting-started) | [Verification](#verification) | [Applications](#applications) | [Roadmap](#roadmap) | [FAQ](#faq) | [License](#license)

</div>

---

## Overview

This project builds a small digital controller the way a real design block is built: define exactly what it must do, implement it in Verilog RTL, then prove with simulation that the implementation matches the definition.

The controller has four single-bit inputs (`reset`, `enable`, `input_a`, `input_b`) and one single-bit output. A reference table covers all 16 input combinations, and every later stage is checked against it. Each stage lives in its own folder with its own documentation, so a reviewer can read, run and check one stage without needing the others.

All data in the project is synthetic. No credentials, personal information or production systems are involved.

## At a Glance

| Item | Detail |
|---|---|
| Design | Four-input combinational controller |
| Inputs | `reset`, `enable`, `input_a`, `input_b` (1 bit each) |
| Output | `out` (1 bit). The specification calls it `output`; that is a reserved Verilog keyword, so the port is `out` |
| Function | `output = (NOT reset) AND enable AND input_a AND input_b` |
| Input space | 16 combinations, all covered exactly once |
| Minterms with output = 1 | m(7) only |
| Reset | Active-high, highest priority |
| Specification validation | 5 of 5 cases passed |
| RTL verification | 16 of 16 input combinations passed, 0 mismatches |
| Language | Verilog HDL (RTL and verification stages), Python 3 (specification stage) |
| License | MIT |

### Project status

| Stage | Folder | Status | What it contains |
|---|---|---|---|
| Logic specification | [specification](specification/) | Complete | Truth table, Boolean derivation, Karnaugh map, clock and reset assumptions, validation evidence, reproducible scripts |
| Verilog RTL | [rtl](rtl/) | Complete | Synthesizable Verilog module (`controller.v`) that implements the specified function |
| Verification | [verification](verification/) | Complete | Self-checking testbench, simulation log and waveform, 16 of 16 combinations passed |

Nothing is marked complete until its evidence is in the repository.

## Background

Real design blocks start from a written specification, not from code. Without one, RTL can only be checked against itself. Here the specification stage produces a complete truth table plus documented assumptions, and those become the independent reference that the testbench compares the RTL against.

The function itself is deliberately small so that the flow is the focus: a reset that overrides everything, an enable that gates the data inputs, and two data inputs that must both be high. That is the same pattern found in many control paths, where a block must stay quiet during reset, wait for enable, and act only when its conditions are all true.

## Function

| reset | enable | input_a | input_b | output |
|:-:|:-:|:-:|:-:|:-:|
| 1 | x | x | x | 0 |
| 0 | 0 | x | x | 0 |
| 0 | 1 | 0 | x | 0 |
| 0 | 1 | x | 0 | 0 |
| 0 | 1 | 1 | 1 | **1** |

`x` means don't care. The full 16-row table is in [specification/data/working/truth_table.md](specification/data/working/truth_table.md).

## Architecture

The function is a single four-input AND gate with the reset input inverted. There is no clock and no internal state.

```
 reset   ----[NOT]----+
 enable  --------------+
                       +---[ AND4 ]---> output
 input_a --------------+
 input_b --------------+
```

Each stage takes the previous stage as its reference:

```
  specification/            rtl/                    verification/
  --------------            ----                    -------------
  truth table         ->    Verilog module    ->    self-checking testbench
  Boolean equation          implements the          compares RTL output with
  reset assumptions         equation                the truth table for all
  validation evidence                               16 combinations
        |                         |                        |
        v                         v                        v
   complete                   complete                 complete
```

## Functional Description

- **Reset priority:** when `reset = 1` the output is 0, whatever the other inputs are.
- **Enable gating:** when `enable = 0` the output is 0.
- **Data condition:** with reset low and enable high, the output is 1 only if both `input_a` and `input_b` are 1.
- **No state:** the output depends only on the present input values. No clock, no setup or hold timing.
- **Bad data:** in the specification model, a missing input or a value other than 0 or 1 is reported as invalid and never replaced with a default.

## Interface

| Signal | Direction | Width | Description |
|---|---|---|---|
| `reset` | Input | 1 bit | Active-high reset, highest priority, forces the output to 0 |
| `enable` | Input | 1 bit | Gates the function: output is 0 whenever enable is 0 |
| `input_a` | Input | 1 bit | Data input a |
| `input_b` | Input | 1 bit | Data input b |
| `out` | Output | 1 bit | 1 only when reset = 0, enable = 1, input_a = 1 and input_b = 1 (called `output` in the specification) |

## How It Works

1. **Read the data.** `src/build_truth_table.py` reads the untouched `practice-data.csv` and checks that it holds 16 records covering every input combination once.
2. **Model the logic.** `src/spec_model.py` is the reference model of the equation, with explicit rules for missing and out-of-range values.
3. **Compare.** The model output is compared with the supplied expected output for every row. Result: 16 of 16 match.
4. **Validate.** `src/run_validation.py` runs five validation cases (normal input, missing input, constraint violation, reset priority, full regression) and writes the results and a run log to `specification/validation/`.
5. **Carry forward.** The truth table is the single source of truth for the RTL and verification stages.

Every assumption behind these steps is listed in [specification/docs/ASSUMPTIONS.md](specification/docs/ASSUMPTIONS.md).

## Getting Started

Requirements for the specification stage: Python 3.8 or newer, no extra packages.

```bash
git clone https://github.com/dhruvalmistry07/digital-controller-rtl-to-verification.git
cd digital-controller-rtl-to-verification/specification
bash run_all.sh
```

Expected result:

```
model vs expected     : 0 mismatches
...
SUMMARY: 5 of 5 validation cases passed
```

Only the optional graphics step of `run_all.sh` needs the `fonttools` package and the Inter font. The finished SVG files are already included.

### Repository structure

```
digital-controller-rtl-to-verification/
|-- README.md                  project overview (this file)
|-- LICENSE                    MIT license
|-- assets/
|   |-- banner.svg             animated project banner
|   `-- footer.svg             animated author footer
|-- specification/             stage 1: logic specification (complete)
|   |-- README.md
|   |-- run_all.sh
|   |-- assets/
|   |-- data/
|   |   |-- original/          untouched input files
|   |   `-- working/           generated truth table
|   |-- docs/                  assumptions and change log
|   |-- src/                   reference model and scripts
|   |-- templates/
|   `-- validation/            results and evidence
|-- rtl/                       stage 2: Verilog RTL (complete)
|   |-- README.md
|   `-- controller.v
`-- verification/              stage 3: testbench and simulation (complete)
    |-- README.md
    |-- tb_controller.v
    |-- tb_validation.v
    |-- run_sim.sh
    |-- simulation.log
    |-- tb_validation.log
    |-- validation-results.csv
    |-- waveform.png
    |-- waveform_validation.png
    |-- Simulation_Report.pdf
    `-- simulation-report.md
```

## Verification

| Item | Result |
|---|---|
| Input combinations covered | 16 of 16, each exactly once |
| Model versus supplied expected output | 16 of 16 rows match, 0 mismatches |
| Validation cases | 5 of 5 passed: normal, missing input, constraint violation, reset priority, full regression |
| Evidence | `specification/validation/validation-results.csv` and `validation/evidence/validation-run.log` |

### RTL verification

| Item | Result |
|---|---|
| Testbench | Self-checking, applies all 16 combinations and compares `out` with the truth table |
| Result | 16 of 16 combinations passed, 0 mismatches |
| Output = 1 | Only for `reset=0 enable=1 input_a=1 input_b=1` (T08) |
| Simulator | Icarus Verilog 12.0 (EDA Playground) |
| Evidence | `verification/simulation.log`, `verification/waveform.png` and the full [simulation report](verification/Simulation_Report.pdf) |

The run can be reproduced from the steps in [verification](verification/). Synthesis is not part of the current scope.

## Applications

The same reset, enable and data-condition pattern appears in:

- Control-path gating, where an action fires only when all conditions hold
- Enable and reset logic around registers and FSM outputs
- Interlock and permission checks
- A small, fully checkable example for learning the specification to RTL to verification flow

## Tools and Technologies

| Tool | Used for | Stage |
|---|---|---|
| Python 3 | Reference model, truth-table builder, validation runner | Specification |
| CSV | Input data, working truth table, validation records | Specification |
| Boolean algebra and Karnaugh map | Deriving and minimising the function | Specification |
| Markdown and SVG | Documentation and graphics | All |
| Git and GitHub | Version control and publishing | All |
| Verilog HDL | RTL implementation | RTL |
| Icarus Verilog and EDA Playground | Self-checking testbench, simulation log and waveform | Verification |

## Roadmap

1. Specification: truth table, assumptions and validation. **Complete.**
2. RTL: Verilog module with a documented port list, reset behaviour and coding choices. **Complete.**
3. Verification: self-checking testbench that applies every combination of the 16-row truth table and reports pass or fail, with simulation log and waveform. **Complete.**
4. Optional extensions: assertions for reset priority and enable gating, a registered-output variant, a parameterised N-input version.

## FAQ

**Why one repository instead of one per stage?**
The three stages describe one design block. Keeping them together shows the full path from definition to proof, and the commit history shows the order in which the work was done.

**Why is the specification written before any RTL?**
RTL without a written specification can only be checked against itself. A truth table and documented assumptions give the testbench something independent to compare with.

**Is the controller sequential?**
No. The supplied data has no clock and each record is a stable input combination, so the function is treated as combinational. The reasoning is in [specification/docs/ASSUMPTIONS.md](specification/docs/ASSUMPTIONS.md).

**Where is the evidence that the specification is correct?**
In `specification/validation/`: the filled validation table and a log of the run that produced it. Every result can be regenerated with one command.

## License

Released under the MIT License. See the [LICENSE](LICENSE) file.

## Author

<div align="center">

<a href="https://github.com/dhruvalmistry07"><img src="https://raw.githubusercontent.com/dhruvalmistry07/digital-controller-rtl-to-verification/main/assets/footer.svg" alt="Dhruval Mistry, GitHub dhruvalmistry07" width="100%"/></a>

</div>