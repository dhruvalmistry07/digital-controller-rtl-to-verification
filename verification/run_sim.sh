#!/usr/bin/env bash
# Usage (from the verification/ folder):  bash run_sim.sh
# Needs Icarus Verilog (iverilog, vvp). Optional: GTKWave to view the VCD.
set -euo pipefail
cd "$(dirname "$0")"
iverilog -o sim.out ../rtl/controller.v tb_controller.v
vvp sim.out | tee simulation.log
echo "Waveform: dump.vcd  (open with: gtkwave dump.vcd)"
