import os
import subprocess
import sys

sys.path.append(".")

from float8 import add_float, decode_float, encode_float, float_to_decimal


def run_float8_checks():
    first_result = add_float(0x6A, 0x18)
    assert first_result == 0x6A
    assert float_to_decimal(first_result) == 2.5

    second_result = add_float(0x6A, 0xC8)
    assert second_result == 0x68
    assert float_to_decimal(second_result) == 2.0

    zero_result = add_float(0x6A, 0xEA)
    assert zero_result == 0
    assert float_to_decimal(zero_result) == 0.0

    sign, exp, mant = decode_float(0x6A)
    rebuilt = encode_float(sign, exp, mant)
    assert rebuilt == 0x6A

    overflow_happened = False
    try:
        add_float(0x7F, 0x7F)
    except OverflowError as err:
        if "FLOAT OVERFLOW" in str(err):
            overflow_happened = True

    assert overflow_happened
    print("Float8 unit checks passed.")


def run_program_files():
    program_files = [
        "tests/role_a_test1.txt",
        "tests/role_a_test2.txt",
        "tests/role_b_test1.txt",
        "tests/role_b_test2.txt",
        "tests/role_c_test1.txt",
        "tests/role_c_test2.txt",
    ]

    for file_path in program_files:
        if not os.path.exists(file_path):
            print("Missing test file:", file_path)
            continue

        completed = subprocess.run(
            [sys.executable, "vole.py", file_path],
            capture_output=True,
            text=True,
        )
        output_text = completed.stdout.strip().replace("\n", " | ")
        print(file_path, "-> exit:", completed.returncode, "|", output_text)


run_float8_checks()
run_program_files()