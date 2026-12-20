# VLSI Digital Controller – Design and Verification

Project Overview

This project focuses on the logic specification, design, and verification of a simulated digital controller using Verilog HDL and Python.

The controller uses reset, enable, and two input signals to determine its output based on a defined Boolean logic expression.

Project Objective

- Develop a digital controller using Verilog HDL.
- Derive and document the Boolean logic expression.
- Generate the complete truth table.
- Verify functionality using a Verilog testbench.
- Use Python for independent logic validation.

Boolean Logic

Output Equation:

Y = NOT(reset) AND enable AND input_a AND input_b

Tools and Technologies

- Verilog HDL
- Xilinx Vivado
- Python
- GitHub

Repository Structure

- "data/" – Practice input data and data dictionary.
- "src/" – Verilog design and Python validation code.
- "testbench/" – Verilog testbench.
- "validation/" – Validation reports and simulation evidence.
- "docs/" – Technical documentation.

Verification Approach

The design is intended to be checked using all 16 possible input combinations.

Python-based logic validation and Verilog behavioral simulation will be used to compare expected and observed outputs.

Project Status

Source code and initial project documentation have been added.

Python execution and Vivado behavioral simulation are pending.

Internship

VLSI Design Internship
SWYNEX Technologies
Task 01 – Specify Logic
