import sys
import float8
from cpu import CPU
from memory import read_program_file, load_program_to_memory


def main():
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
        return

    initial_memory = memory.copy()

    cpu = CPU(memory, start_address, float8)
    cpu.run()

    print("OUTPUT:")
    for output_text in cpu.outputs:
        print("  " + output_text)
    if trace_enabled:
        print("TRACE:")
        print(" STEP PC IR INSTRUCTION           EFFECT")
        for trace_line in cpu.trace_entries:
            print(trace_line)
    
    print("FINAL STATE:")
    print(f"{cpu.stop_reason} at PC={cpu.stop_pc:02X} after {cpu.step_count} steps")

    registers = []
    for i in range(16):
        registers.append("R" + format(i, "X") + "=" + format(cpu.registers[i], "02X"))

    print(" ".join(registers[0:8]))
    print(" ".join(registers[8:16]))
       
    changed_memory = []

    for i in range(256):
        if cpu.memory[i] != initial_memory[i]:
            changed_memory.append("[" + format(i, "02X") + "]=" + format(cpu.memory[i], "02X"))

    if len(changed_memory) > 0:
        print("Changed memory: " + " ".join(changed_memory))
    else:
        print("Changed memory: none")

if __name__ == "__main__":
    main()
