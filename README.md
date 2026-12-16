# Vole Machine Simulator

**Course:** COE101 – Introduction to Computer Engineering  
**Submission Date:** 16/12/2026

## Team Members & Responsibilities

* **Zeynep Sema Sukas** (`26060102068`) — **Role A:** Memory management, program loader, and input validation (`memory.py`)
* **Halil Mert Batır** (`25060102053`) — **Role B:** CPU fetch-decode-execute cycle, integer/logical operations, and branching (`cpu.py`)
* **Abdüssamet Celep** (`25060102013`) — **Role C:** 8-bit floating-point arithmetic, overflow handling, and test suite (`float8.py`, `tests/`)

## Overview

This project is a Python implementation of the **Vole Machine Simulator** based on the Brookshear architecture. It simulates a simple computer with:
* **256-byte addressable memory** (`00` to `FF`) storing both instructions and data
* **16 general-purpose registers** (`R0` to `RF`)
* **Program Counter (PC)** and **Instruction Register (IR)**
* **8-bit floating-point unit** using 1 sign bit, 3 excess-4 exponent bits, and 4 mantissa bits

## Project Structure

```text
vole-machine-simulator/
├── vole.py                  # Main CLI entry point
├── memory.py                # 256-byte memory and hex program loader
├── cpu.py                   # Instruction execution and trace formatting
├── float8.py                # 8-bit floating-point encoding, decoding, and addition
├── README.md                # Project documentation
└── tests/
    ├── role_a_test1.txt     # Role A test program 1
    ├── role_a_test2.txt     # Role A test program 2
    ├── role_b_test1.txt     # Role B test program 1
    ├── role_b_test2.txt     # Role B test program 2
    ├── role_c_test1.txt     # Role C normal float addition test
    ├── role_c_test2.txt     # Role C float overflow test
    ├── test_memory.py       # Memory unit tests
    ├── test_runner.py       # Automated unit & integration test runner
    └── expected_results.txt # Expected outputs and final states for all tests
