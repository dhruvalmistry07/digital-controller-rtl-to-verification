<div align="center">

<img src="assets/banner.svg" alt="Digital Controller from logic specification to RTL to verification, by Dhruval Mistry" width="100%"/>

<br/>

<b>A four-input digital controller taken step by step from logic specification to Verilog RTL to simulation-based verification, with every stage documented, validated and reproducible.</b>

<br/><br/>

![Specification](https://img.shields.io/badge/Specification-Complete-34D399?style=for-the-badge)
![RTL](https://img.shields.io/badge/Verilog_RTL-Planned-F59E0B?style=for-the-badge)
![Verification](https://img.shields.io/badge/Verification-Planned-F59E0B?style=for-the-badge)
![Validation](https://img.shields.io/badge/Spec_Validation-5_of_5_passed-34D399?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3-3B82F6?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-FF3B4E?style=for-the-badge)

<br/>

[Overview](#overview) | [Project Stages](#project-stages) | [Controller Summary](#controller-summary) | [Design Flow](#design-flow) | [Specification Results](#specification-results) | [Repository Structure](#repository-structure) | [Getting Started](#getting-started) | [Tools](#tools-and-technologies) | [Roadmap](#roadmap) | [FAQ](#faq) | [Author](#author)

</div>

---

## Overview

This project builds a small digital controller the way a real design block is built: first define exactly what it must do, then implement it in RTL, then prove with simulation that the implementation matches the definition.

The controller has four single-bit inputs (reset, enable, input_a, input_b) and one single-bit output. A reference table of expected outputs covers all 16 input combinations. Each stage of the project lives in its own folder with its own documentation, so a reviewer can read, run and check one stage without needing the others.

All data in the project is synthetic. No credentials, personal information or production systems are involved.

## Project Stages

| Stage | Folder | Status | What it contains |
|---|---|---|---|
| Logic specification | [specification](specification/) | Complete | Truth table, Boolean derivation, Karnaugh map, clock and reset assumptions, validation evidence, reproducible scripts |
| Verilog RTL | [rtl](rtl/) | Planned | Synthesizable Verilog module that implements the specified function |
| Verification | [verification](verification/) | Planned | Self-checking testbench, simulation results and pass or fail report against the specification |

The status column is kept up to date as each stage is added. Nothing is marked complete until its evidence is in the repository.

## Controller Summary

| Signal | Direction | Width | Description |
|---|---|---|---|
| reset | Input | 1 bit | Active-high reset, highest priority, forces the output to 0 |
| enable | Input | 1 bit | Gates the function: output is 0 whenever enable is 0 |
| input_a | Input | 1 bit | Data input a |
| input_b | Input | 1 bit | Data input b |
| output | Output | 1 bit | 1 only when reset = 0, enable = 1, input_a = 1 and input_b = 1 |

Specified function:

```
output = (NOT reset) AND enable AND input_a AND input_b
```

The function is combinational: it needs no clock and holds no state. Missing or out-of-range input values are reported as invalid and never replaced with a default.

## Design Flow

```
  specification/            rtl/                    verification/
  --------------            ----                    -------------
  truth table         ->    Verilog module    ->    self-checking testbench
  Boolean equation          implements the          compares RTL output with
  reset assumptions         equation                the truth table for all
  validation evidence                               16 combinations
        |                         |                        |
        v                         v                        v
   complete                   planned                  planned
```

Each stage takes the previous stage as its reference. The truth table from the specification stage is the single source of truth for the later stages.

## Specification Results

| Item | Result |
|---|---|
| Input combinations covered | 16 of 16, each exactly once |
| Minterms with output = 1 | m(7) only: reset 0, enable 1, input_a 1, input_b 1 |
| Model versus supplied expected output | 16 of 16 rows match, 0 mismatches |
| Reset behaviour | Active-high, overrides all other inputs |
| Validation cases | 5 of 5 passed: normal, missing input, constraint violation, reset priority, full regression |

Full details, the Karnaugh map, the timing view of all 16 rows and every assumption are in [specification/README.md](specification/README.md).

## Repository Structure

```
digital-controller-rtl-to-verification/
|-- README.md                  project overview (this file)
|-- LICENSE                    MIT license
|-- assets/
|   `-- banner.svg             animated project banner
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
|-- rtl/                       stage 2: Verilog RTL (planned)
|   `-- README.md
`-- verification/              stage 3: testbench and simulation (planned)
    `-- README.md
```

## Getting Started

Requirements for the specification stage: Python 3.8 or newer, no extra packages.

```bash
git clone https://github.com/dhruvalmistry2007/digital-controller-rtl-to-verification.git
cd digital-controller-rtl-to-verification/specification
bash run_all.sh
```

Expected result:

```
model vs expected     : 0 mismatches
...
SUMMARY: 5 of 5 validation cases passed
```

Only the optional graphics step of run_all.sh needs the fonttools package and the Inter font. The finished SVG files are already included.

## Tools and Technologies

| Tool | Used for | Stage |
|---|---|---|
| Python 3 | Reference model, truth-table builder, validation runner | Specification |
| CSV | Input data, working truth table, validation records | Specification |
| Boolean algebra and Karnaugh map | Deriving and minimising the function | Specification |
| Markdown and SVG | Documentation and graphics | All |
| Git and GitHub | Version control and publishing | All |
| Verilog HDL | RTL implementation | RTL (planned) |
| Testbench and waveform simulation | Verifying RTL against the truth table | Verification (planned) |

Tools listed as planned are not yet used in this repository.

## Roadmap

1. Specification: truth table, assumptions and validation. Complete.
2. RTL: write a Verilog module for the specified function and document its port list, reset behaviour and coding choices.
3. Verification: write a self-checking testbench that reads the 16-row truth table, applies every combination, compares the RTL output and reports pass or fail. Record simulation results and waveforms.
4. Optional extensions: assertions for reset priority and enable gating, a registered-output variant, a parameterised N-input version.

## FAQ

**Why one repository instead of one per stage?**
The three stages describe one design block. Keeping them together shows the full path from definition to proof, and the commit history shows the order in which the work was done.

**Why is the specification written before any RTL?**
RTL without a written specification can only be checked against itself. A truth table and documented assumptions give the testbench something independent to compare with.

**Is the controller sequential?**
No. The supplied data has no clock and each record is a stable input combination, so the function is treated as combinational. The reasoning is in specification/docs/ASSUMPTIONS.md.

**Where is the evidence that the specification is correct?**
In specification/validation/: the filled validation table, and a log of the run that produced it. Every result can be regenerated with one command.

## License

Released under the MIT License. See the [LICENSE](LICENSE) file.

## Author

<div align="center">

<b>Dhruval Mistry</b>

Digital VLSI Engineer

<a href="https://github.com/dhruvalmistry07"><img src="https://img.shields.io/badge/GITHUB-DHRUVALMISTRY2007-FF3B4E?style=for-the-badge&logo=github&logoColor=white" alt="GitHub profile of Dhruval Mistry"/></a>

<br/><br/>

<img src="assets/footer.svg" alt="" width="100%"/>

</div>
