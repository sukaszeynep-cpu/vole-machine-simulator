import sys
sys.path.append(".")
sys.path.append("..")

from memory import (
    create_memory,
    write_memory,
    read_memory,
    display_memory,
    read_program_file,
    parse_program_lines
)
memory = create_memory()

assert len(memory) == 256

assert all(value == 0 for value in memory)

write_memory(memory, 0, 11)
write_memory(memory, 255, 99)

assert read_memory(memory, 0) == 11
assert read_memory(memory, 255) == 99

write_memory(memory, 10, 75)
assert read_memory(memory, 10) == 75

assert read_memory(memory, 20) == 0

assert read_memory(memory, 300) is None
assert read_memory(memory, -1) is None
assert read_memory(memory, 256) is None

write_memory(memory, -1, 50)
write_memory(memory, 256, 50)

print("All memory tests passed!")

display_memory(memory)

lines = read_program_file("program.txt")
memory = parse_program_lines(lines)

if memory is None:
    print("Program contains errors. Memory was not loaded.")
else:
    print("Memory address 00:", memory[0])
    print("Memory address 01:", memory[1])
    print("Memory address 02:", memory[2])