# SWYNEX VLSI Design Internship — Task 02 Report
## Write Verilog: Digital Controller (Simulated)

### 1. Objective
Implement a small synthesizable Verilog module using the Boolean logic derived in Task 01. The project uses only the supplied fictional practice dataset and clearly labelled synthetic input-error examples.

### 2. Design carried forward from Task 01
The previous task specified the function:

\[
Y = \overline{Reset} \cdot Enable \cdot A \cdot B
\]

The output is HIGH only when Reset is LOW and Enable, A, and B are HIGH. Reset is active-HIGH and dominant. The source data contains all 16 combinations of the four binary inputs. The Task 01 report records 16/16 Python reference-model matches and 5/5 targeted model checks; it also states that its Verilog files had not been executed in an HDL simulator.

### 3. Verilog implementation
The module `digital_controller` uses four one-bit inputs (`reset`, `enable`, `input_a`, and `input_b`) and one one-bit output (`y`). The continuous assignment is:

```verilog
assign y = (~reset) & enable & input_a & input_b;
```

This is combinational synthesizable RTL. No clock, state register, latch, counter, or delay is used.

### 4. Input data and assumptions
The supplied fields are `case_id`, `reset`, `enable`, `input_a`, `input_b`, and `expected_output`. The identifier is kept as text. The five data fields other than `case_id` are treated as binary values. `expected_output` is a reference value for validation, not a Verilog input port. Each RTL signal is one bit; physical units are not applicable.

Missing or non-binary CSV values are rejected by the Python validator rather than silently replaced. Since a one-bit Verilog port cannot represent an empty field or the integer 2, these two data-quality cases are checked before RTL simulation.

### 5. Validation evidence
The Python validator checks all 16 supplied rows against the Boolean reference function. It also checks the three required validation-template cases:
1. Normal input: T08, expected output 1.
2. Missing input: synthetic S01, where `input_a` is empty; expected validator response `MISSING_INPUT: input_a`.
3. Constraint violation: synthetic S02, where `input_a=2`; expected validator response `INVALID_INPUT: input_a=2`.

The generated CSV files and `results/test-log.txt` record expected and observed results. The Python reference-model check is not represented as HDL simulation.

### 6. HDL testbench
`tb/tb_digital_controller.v` applies all 16 supplied binary combinations and compares the DUT output with the corresponding expected output. The testbench is included for execution in Vivado or Icarus Verilog. It has not been executed in the package-generation environment; therefore no HDL simulation pass is claimed. After running it, retain the simulator transcript and waveform as additional evidence.

### 7. Reproducibility
From the project root, run:

```bash
python validation/validate.py
```

For Icarus Verilog:

```bash
iverilog -g2005 -o results/tb_digital_controller.vvp rtl/digital_controller.v tb/tb_digital_controller.v
vvp results/tb_digital_controller.vvp
```

For Vivado, add the RTL file as a Design Source and the testbench as a Simulation Source, set `tb_digital_controller` as the simulation top, and run Behavioral Simulation.

### 8. Limitations
This is a fictional simulated controller. No physical FPGA implementation, pin assignment, synthesis result, timing sign-off, power result, or hardware verification is claimed.
