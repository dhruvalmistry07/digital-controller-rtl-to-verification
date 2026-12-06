# Verilog RTL

Status: planned. No RTL has been added to this folder yet.

## Scope

This stage will implement the controller defined in [../specification](../specification/) as a synthesizable Verilog module.

Reference behaviour (from the specification):

```
output = (NOT reset) AND enable AND input_a AND input_b
```

## Planned contents

- Verilog module for the controller with a documented port list
- Notes on reset polarity and priority, following the specification assumptions
- Short design notes explaining coding choices

## Acceptance

This stage is complete when the module is in this folder and the verification stage shows that its output matches the specification truth table for all 16 input combinations.
