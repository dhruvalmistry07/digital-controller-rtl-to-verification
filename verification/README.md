# Verification

Status: planned. No testbench or simulation results have been added to this folder yet.

## Scope

This stage will verify the RTL from [../rtl](../rtl/) against the truth table from [../specification](../specification/).

## Planned contents

- Self-checking testbench that applies all 16 input combinations
- Comparison of the RTL output with the expected output of the truth table, with pass or fail reporting
- Simulation log and waveform of the run
- Short report listing what was checked and the result

## Acceptance

This stage is complete when the testbench passes for all 16 combinations, the simulation log and waveform are stored here, and the run can be reproduced from the instructions in this folder.
