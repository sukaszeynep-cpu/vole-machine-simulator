
import sys
import float8
from cpu import CPU
from memory import read_program_file, load_program_to_memory


def main():
    print("Vole Machine Simulator")

    if len(sys.argv) < 2:
        print("Please provide a program file.")
        return

    filename = sys.argv[1]
    start_address = 0
    trace_enabled = "--trace" in sys.argv

    if "--start" in sys.argv:
        start_index = sys.argv.index("--start")

        if start_index + 1 >= len(sys.argv):
            print("Please provide a start address.")
            return

        try:
            start_address = int(sys.argv[start_index + 1], 16)
            if not 0 <= start_address <= 255:
                raise ValueError
        except ValueError:
            print("Invalid start address!")
            return

    lines = read_program_file(filename)
    if lines is None:
        return

    memory = load_program_to_memory(lines)
    if memory is None:
        print("Program contains errors. Memory was not loaded.")
        return

    print(f"Start address: {start_address:02X}")
    print("Program loaded successfully!")

    initial_memory = memory.copy()

    cpu = CPU(memory, start_address, float8)
    cpu.run()

    print("OUTPUT:")
    for output_text in cpu.outputs:
        print(" " + output_text)

    print("\nFINAL STATE")
    print("Stop reason:", cpu.stop_reason)
    print("Stop PC:", format(cpu.stop_pc, "02X"))

    print("\nREGISTERS:")
    for i in range(16):
        print("R" + format(i, "X") + ":", format(cpu.registers[i], "02X"))

    print("\nCHANGED MEMORY:")
    for i in range(256):
        if memory[i] != initial_memory[i]:
            print(format(i, "02X") + ":", format(memory[i], "02X"))


if __name__ == "__main__":
    main()
