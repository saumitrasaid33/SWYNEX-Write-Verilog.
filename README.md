# SWYNEX VLSI Design Internship — Task 02: Write Verilog

## 1. Project objective
Implement a small synthesizable digital-controller module using the logic specified in Task 01.

## 2. Logic carried forward from Task 01
The Boolean function is:

`Y = (~reset) & enable & input_a & input_b`

The output is HIGH only when `reset=0`, `enable=1`, `input_a=1`, and `input_b=1`.
The reset is active-HIGH and dominant. The design is combinational and does not require a clock.

## 3. Files
- `rtl/digital_controller.v` — synthesizable Verilog module.
- `tb/tb_digital_controller.v` — Verilog testbench with all 16 supplied binary cases.
- `validation/validate.py` — Python reference-model and input-quality validator.
- `data/original/` — unchanged copies of the supplied CSV files.
- `data/working/practice-data-output.csv` — supplied data plus observed output and result.
- `results/truth-table.csv` — 16-case reference-model output.
- `results/validation-results.csv` — three required validation cases.
- `results/validation-template-filled.csv` — completed copy of the validation template.
- `results/test-log.txt` — reproducible Python validation log.
- `docs/Task_02_Report.md` and `.pdf` — short design report.

## 4. Signal definitions and assumptions
| Signal / field | Direction / use | Width / allowed values |
|---|---|---|
| `reset` | Input; active-HIGH reset override | 1 bit, 0 or 1 |
| `enable` | Input; active-HIGH enable | 1 bit, 0 or 1 |
| `input_a` | Input A | 1 bit, 0 or 1 |
| `input_b` | Input B | 1 bit, 0 or 1 |
| `y` | Verilog output | 1 bit, 0 or 1 |
| `expected_output` | CSV reference value, not a Verilog input port | 0 or 1 |
| `case_id` | CSV identifier | Text; preserved as text |

No clock, state register, latch, counter, frequency, or physical timing requirement is specified. Missing and non-binary CSV values are rejected by the Python validator; they are not converted silently. The Verilog module has 1-bit ports, so values such as `2` or an empty CSV cell must be caught before driving the RTL.

## 5. Validation
Run:
```bash
python validation/validate.py
```
The script checks all 16 supplied records and runs three required data-validation cases:
- Normal input: source row T08.
- Missing input: synthetic row S01, with `input_a` empty.
- Constraint violation: synthetic row S02, with `input_a=2`.

The Python log validates the reference logic and CSV input handling. It is not HDL simulation evidence.

## 6. HDL simulation
The testbench is provided but has not been executed in this package environment. To run with Icarus Verilog from the project root:
```bash
iverilog -g2005 -o results/tb_digital_controller.vvp rtl/digital_controller.v tb/tb_digital_controller.v
vvp results/tb_digital_controller.vvp
```
The testbench should report 16 PASS cases and 0 FAIL cases if the HDL simulator run succeeds. Capture the simulator transcript and waveform as evidence after actually running it.

In Xilinx Vivado: add `rtl/digital_controller.v` as a Design Source, add `tb/tb_digital_controller.v` as a Simulation Source, set `tb_digital_controller` as the simulation top, and run Behavioral Simulation.

## 7. Limitations
This is a fictional practice case. No FPGA pin mapping, synthesis report, timing sign-off, power analysis, or hardware test is claimed. The Verilog testbench must be run in an HDL simulator before claiming HDL simulation has passed.
