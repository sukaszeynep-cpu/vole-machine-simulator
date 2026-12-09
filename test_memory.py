from memory import create_memory, write_memory, read_memory

memory = create_memory()

write_memory(memory, 10, 75)

print(read_memory(memory, 10))
print(read_memory(memory, 20))
print(read_memory(memory, 300))