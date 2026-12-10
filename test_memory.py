from memory import create_memory, write_memory, read_memory, display_memory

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