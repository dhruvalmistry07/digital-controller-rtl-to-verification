# Verilog RTL

Status: **complete.** The module is in [controller.v](controller.v) and passes the verification stage for all 16 input combinations.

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
- Only synthesizable constructs are used (`assign` with bitwise operators).

## Acceptance

This stage is complete: the module is in this folder and the verification stage shows that its output matches the specification truth table for all 16 input combinations (see [../verification](../verification/)).
