<div align="center">

<img src="https://raw.githubusercontent.com/dhruvalmistry07/digital-controller-rtl-to-verification/main/assets/banner.svg" alt="Specify Logic - truth table, clock and reset assumptions, validation evidence" width="100%"/>

<br/>

<b>A fully specified, fully validated 4-input control function: complete truth table, Boolean derivation, clock and reset assumptions, and reproducible test evidence.</b>

<br/><br/>

<img src="https://img.shields.io/badge/HDL-VERILOG-FF3B4E?labelColor=111827&style=for-the-badge" alt="HDL Verilog"/>
<img src="https://img.shields.io/badge/STAGE-SPECIFY_LOGIC-FF3B4E?labelColor=111827&style=for-the-badge" alt="Stage Specify Logic"/>
<img src="https://img.shields.io/badge/SCRIPTING-PYTHON_3-FF3B4E?labelColor=111827&style=for-the-badge" alt="Scripting Python 3"/>
<img src="https://img.shields.io/badge/DOMAIN-DIGITAL_VLSI-FF3B4E?labelColor=111827&style=for-the-badge" alt="Domain Digital VLSI"/>
<br/>
<img src="https://img.shields.io/badge/Truth_Table-16_of_16_rows-FF3B4E?labelColor=111827&style=flat" alt="Truth table"/>
<img src="https://img.shields.io/badge/Validation-5_of_5_passed-FF3B4E?labelColor=111827&style=flat" alt="Validation"/>
<img src="https://img.shields.io/badge/Logic-Combinational-FF3B4E?labelColor=111827&style=flat" alt="Logic Combinational"/>
<img src="https://img.shields.io/badge/License-MIT-FF3B4E?labelColor=111827&style=flat" alt="License MIT"/>

<br/>

[Project Home](../README.md) | [Overview](#overview) | [Key Results](#key-results) | [Input Data](#input-data) | [Logic Derivation](#logic-derivation) | [Truth Table](#truth-table) | [Clock and Reset](#clock-and-reset-assumptions) | [Validation](#validation) | [Workflow](#original-to-output-workflow) | [Structure](#repository-structure) | [Reproduce](#how-to-reproduce) | [Tools](#tools-and-technologies) | [Limitations](#limitations) | [FAQ](#faq) | [Author](#author)

</div>

---

## Overview

This folder is the specification stage of the digital-controller-rtl-to-verification project. It is a complete logic specification of a small digital controller. The controller has four single-bit inputs (reset, enable, input_a, input_b) and one single-bit output. A practice data file lists the expected output for every input combination, and this project turns that data into a clear specification that another engineer could implement without asking questions.

The specification consists of four parts:

- a complete 16-row truth table
- the Boolean equation that reproduces the table, with a Karnaugh map and gate-level view
- written clock and reset assumptions
- a validation record with expected result, observed result and evidence for every test

Everything is generated from the untouched original input by small Python scripts, so any reviewer can re-run the work and get identical results.

The data in this project is synthetic and fictional. No credentials, personal information or production systems are involved.

## Key Results

| Item | Result |
|---|---|
| Input records | 16 of 16 input combinations, each covered exactly once |
| Specified function | output = (NOT reset) AND enable AND input_a AND input_b |
| Minterms with output = 1 | m(7) only, which is row T08 |
| Model versus supplied expected_output | 16 of 16 rows match, 0 mismatches |
| Reset behaviour | Active-high, overrides everything: reset = 1 forces output = 0 |
| Clock | None required, the function is combinational |
| Validation cases | 5 of 5 passed (normal, missing input, constraint violation, reset priority, full regression) |
| Missing or invalid inputs | Reported as INVALID with a reason code, never silently replaced |

## Input Data

Two supplied files describe the practice case.

practice-data.csv has 16 records and 6 fields.

| Field | Meaning |
|---|---|
| case_id | Synthetic identifier, kept as text (T01 to T16) |
| reset | Reset input, one bit |
| enable | Enable input, one bit |
| input_a | Data input a, one bit |
| input_b | Data input b, one bit |
| expected_output | Expected output for that combination, one bit |

data-dictionary.csv documents each field with an example and a meaning. All values are fictional practice values and have no physical units.

Both files are stored unchanged in data/original/. The exact SHA-256 values are listed in docs/CHANGES.md so unchanged status can be verified at any time.

## Logic Derivation

### Observations from the data

1. The output is 1 in exactly one of the 16 rows: reset = 0, enable = 1, input_a = 1, input_b = 1.
2. Every row with reset = 1 has output 0, so reset overrides the other inputs.
3. Every row with enable = 0 has output 0, so enable gates the function.
4. With reset = 0 and enable = 1 the output follows input_a AND input_b.

### Boolean equation

```
output = (NOT reset) AND enable AND input_a AND input_b
       = reset' . enable . input_a . input_b
```

In sum-of-minterms form, using the bit order reset, enable, input_a, input_b:

```
output = m(7)          (binary 0111)
```

### Karnaugh map

Rows are reset and enable, columns are input_a and input_b, written in Gray code order.

```
                      input_a input_b
                      00    01    11    10
reset enable   00  |   0     0     0     0
               01  |   0     0     1     0
               11  |   0     0     0     0
               10  |   0     0     0     0
```

There is a single 1, so no grouping is possible and the minimal form is the single four-literal product term shown above.

### Gate-level view

```
reset   ----[NOT]----+
                     |
enable  -------------+
                     +----[ AND4 ]----  output
input_a -------------+
                     |
input_b -------------+
```

One inverter and one four-input AND gate implement the whole function.

## Truth Table

Row index is the decimal value of the bits reset, enable, input_a, input_b. The case_id column is the identifier from practice-data.csv.

| case_id | row_index | reset | enable | input_a | input_b | expected_output |
|---|---|---|---|---|---|---|
| T01 | 0 | 0 | 0 | 0 | 0 | 0 |
| T02 | 1 | 0 | 0 | 0 | 1 | 0 |
| T03 | 2 | 0 | 0 | 1 | 0 | 0 |
| T04 | 3 | 0 | 0 | 1 | 1 | 0 |
| T05 | 4 | 0 | 1 | 0 | 0 | 0 |
| T06 | 5 | 0 | 1 | 0 | 1 | 0 |
| T07 | 6 | 0 | 1 | 1 | 0 | 0 |
| T08 | 7 | 0 | 1 | 1 | 1 | **1** |
| T09 | 8 | 1 | 0 | 0 | 0 | 0 |
| T10 | 9 | 1 | 0 | 0 | 1 | 0 |
| T11 | 10 | 1 | 0 | 1 | 0 | 0 |
| T12 | 11 | 1 | 0 | 1 | 1 | 0 |
| T13 | 12 | 1 | 1 | 0 | 0 | 0 |
| T14 | 13 | 1 | 1 | 0 | 1 | 0 |
| T15 | 14 | 1 | 1 | 1 | 0 | 0 |
| T16 | 15 | 1 | 1 | 1 | 1 | 0 |

The machine-readable version, including the model output and a match column for every row, is data/working/truth_table.csv.

### Timing view of the truth table

Each column below is one truth-table row. The highlighted column T08 is the only one where the output goes high.

<div align="center">
<img src="assets/truth-table-waveform.svg" alt="Timing view of all 16 truth table rows" width="100%"/>
</div>

## Clock and Reset Assumptions

The full list is in docs/ASSUMPTIONS.md. The ones that matter most:

| Topic | Assumption |
|---|---|
| Clock | The practice data has no clock column and every record is a stable input combination, so the function is treated as combinational and level-sensitive. No clock, setup time or hold time is specified. |
| Reset polarity | Active-high. reset = 1 holds the controller in reset. |
| Reset priority | Reset overrides every other input. With reset = 1 the output is 0 for all combinations of enable, input_a and input_b. |
| Reset timing | Behaves as an immediate override of the output, consistent with the combinational treatment. |
| State | None. The output depends only on the present value of the four inputs. |
| Input values | Each input is exactly the character 0 or 1. |
| Missing input | Never replaced with a default. Reported as INVALID, reason MISSING_INPUT. |
| Out-of-range input | Reported as INVALID, reason OUT_OF_RANGE. |
| Later clocked implementation | Keep active-high reset, reset priority over enable and the same output for each combination. Synchronous or asynchronous reset is then a separate design decision. |

## Validation

Each test records the expected result, the observed result and the evidence. All results come from running src/run_validation.py, which writes validation/validation-results.csv and validation/evidence/validation-run.log.

| Test | Case | Input | Expected | Observed | Result |
|---|---|---|---|---|---|
| T01 | Normal input | reset=0, enable=1, input_a=1, input_b=1 | status=OK output=1 | status=OK output=1 | PASS |
| T02 | Missing or empty input | reset=0, enable=1, input_a=1, input_b=(empty) | status=INVALID reason=MISSING_INPUT:input_b | status=INVALID reason=MISSING_INPUT:input_b | PASS |
| T03 | Constraint violation | reset=0, enable=1, input_a=2, input_b=1 | status=INVALID reason=OUT_OF_RANGE:input_a=2 | status=INVALID reason=OUT_OF_RANGE:input_a=2 | PASS |
| T04 | Reset priority | reset=1, enable=1, input_a=1, input_b=1 | status=OK output=0 | status=OK output=0 | PASS |
| T05 | Full regression | all 16 records of practice-data.csv | 16 of 16 rows match | 16 of 16 rows match | PASS |

Notes:

- T01 to T03 cover the three essential cases (normal input, missing input, constraint violation) and keep the names from validation-template.csv. T04 and T05 are extra tests added for stronger coverage.
- Test IDs here are test numbers. The case_id values T01 to T16 in the truth table are practice-data rows. Evidence text says which one is meant.
- The evidence column in validation-results.csv carries the exact model call and the supporting row of the input file for every test.

## Original-to-Output Workflow

```
data/original/practice-data.csv        (untouched input, 16 records)
data/original/data-dictionary.csv      (untouched field definitions)
            |
            |  src/build_truth_table.py
            |  - checks header, 16 records, all 16 combinations present once
            |  - runs src/spec_model.py on every row
            |  - adds row_index, model_output, match
            v
data/working/truth_table.csv           (working output)
data/working/truth_table.md            (same table as Markdown)
            |
            |  src/run_validation.py
            |  - fills templates/validation-template.csv
            |  - T01 normal, T02 missing, T03 violation, T04 reset, T05 regression
            v
validation/validation-results.csv      (expected, observed, pass_fail, evidence)
validation/evidence/validation-run.log (console record of the run)
            |
            |  src/make_assets.py
            v
assets/truth-table-waveform.svg and ../assets/banner.svg
```

A short explanation of every change between original and working files is in docs/CHANGES.md.

## Repository Structure

```
specification/
|-- README.md
|-- run_all.sh
|-- assets/
|   `-- truth-table-waveform.svg
|-- data/
|   |-- original/
|   |   |-- practice-data.csv
|   |   `-- data-dictionary.csv
|   `-- working/
|       |-- truth_table.csv
|       `-- truth_table.md
|-- docs/
|   |-- ASSUMPTIONS.md
|   `-- CHANGES.md
|-- src/
|   |-- spec_model.py
|   |-- build_truth_table.py
|   |-- run_validation.py
|   `-- make_assets.py
|-- templates/
|   `-- validation-template.csv
`-- validation/
    |-- validation-results.csv
    `-- evidence/
        `-- validation-run.log
```

## How to Reproduce

Requirements: Python 3.8 or newer. The truth table and validation scripts need no extra packages. Only regenerating the SVG graphics needs fonttools and the Inter font.

```bash
git clone https://github.com/dhruvalmistry07/digital-controller-rtl-to-verification.git
cd digital-controller-rtl-to-verification/specification
bash run_all.sh
```

The three steps in run_all.sh are build, validate and regenerate graphics. The graphics step is optional because the finished SVG files are already included.

Expected console result:

```
records read          : 16
all 16 combinations   : covered exactly once
model vs expected     : 0 mismatches
minterms (output = 1) : m(7)
...
SUMMARY: 5 of 5 validation cases passed
```

To run a single step:

```bash
python3 src/build_truth_table.py     # builds data/working/truth_table.csv
python3 src/run_validation.py        # writes validation/validation-results.csv
python3 src/make_assets.py           # regenerates the two SVG graphics (needs fonttools and the Inter font)
```

To confirm the original inputs were not changed, compare sha256sum of the files in data/original/ with the values in docs/CHANGES.md.

## Tools and Technologies

| Tool | Used for |
|---|---|
| Python 3 (standard library only) | Reference model, truth-table builder, validation runner, SVG generator |
| CSV | Input data, working truth table, validation records |
| Boolean algebra and Karnaugh map | Deriving and minimising the specified function |
| Markdown | README and documentation |
| SVG and Inter typeface | Animated banner and timing view of the truth table (text converted to outlines) |
| Git and GitHub | Version control and publishing |
| Shell script | One-command rebuild (run_all.sh) |

## Specification Summary

For quick reference, the entire specification in one place:

```
inputs      reset, enable, input_a, input_b      (1 bit each, values 0 or 1)
output      output                                (1 bit)
function    output = (NOT reset) AND enable AND input_a AND input_b
reset       active-high, highest priority, forces output = 0
clock       none, combinational
invalid     blank value or value not in {0, 1} -> INVALID, never defaulted
```

## Limitations

- The specification is derived from a 16-row practice file. It is complete for four single-bit inputs, but it does not describe any behaviour over time because the data has no clock or sequence information.
- The clock and reset assumptions are design decisions documented for this specification. They are not taken from an external requirement document.
- No RTL has been simulated or synthesized in this repository, so there are no waveforms from a hardware simulator and no timing or area figures. The waveform graphic is drawn from the truth-table data, not from a simulation run.
- Validation exercises the Python reference model of the specification. It shows that the specification is consistent with the supplied data and that invalid inputs are handled as documented. It does not verify a hardware implementation.
- Data is synthetic. Results say nothing about any real product.

## Possible Extensions

- Write a SystemVerilog module for the equation and a self-checking testbench that reads practice-data.csv.
- Add a registered-output variant with synchronous reset and compare its timing behaviour against this specification.
- Add a parameterised version with N data inputs and a reduction AND.
- Add SystemVerilog assertions that encode the reset priority and enable gating rules.

## FAQ

**Why is the function treated as combinational?**
The supplied data has no clock column and each record is an independent, stable input combination. Nothing in the data requires memory of earlier inputs, so adding a clock would be an unsupported assumption.

**Why does reset have priority over enable?**
Rows T13 to T16 have reset = 1 and enable = 1 and all of them have output 0. If enable could override reset, the output would be 1 for T16. Reset priority is therefore required by the data.

**Why is a missing value reported as INVALID instead of treated as 0?**
Treating a blank as 0 would hide a data problem and could produce a wrong output without any warning. This specification therefore never replaces missing values silently and reports them instead.

**What does the validation prove, and what does it not prove?**
It proves that the written equation reproduces all 16 supplied expected outputs and that the documented invalid-input behaviour is implemented in the reference model. It does not prove anything about a hardware implementation, because none is included.

**Why is there only one minterm?**
The function is a four-input AND with one inverted input, so exactly one of the 16 combinations makes it true.

**Can the assumptions be changed?**
Yes. Every assumption is listed in docs/ASSUMPTIONS.md. If one changes, update the model in src/spec_model.py, re-run run_all.sh and check that the validation results still pass.

## License

Released under the MIT License. See the LICENSE file in the repository root.

## Author

<div align="center">

<b>Dhruval Mistry</b>

Digital VLSI Engineer

<a href="https://github.com/dhruvalmistry07"><img src="https://img.shields.io/badge/GITHUB-DHRUVALMISTRY07-FF3B4E?labelColor=111827&style=for-the-badge&logo=github&logoColor=white" alt="GitHub profile of Dhruval Mistry"/></a>

<br/><br/>

<img src="https://raw.githubusercontent.com/dhruvalmistry07/digital-controller-rtl-to-verification/main/assets/footer.svg" alt="" width="100%"/>

</div>
