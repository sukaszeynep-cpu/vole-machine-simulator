
import sys
sys.path.append(".")

from memory import create_memory, write_memory, read_memory

# Test 1: Create memory
memory = create_memory()
assert len(memory) == 256

# Test 2: Write and read
write_memory(memory, 10, 25)
assert read_memory(memory, 10) == 25

# Test 3: Empty memory
assert read_memory(memory, 20) == 0

# Test 4: Invalid addresses
assert read_memory(memory, 300) is None
assert read_memory(memory, -1) is None

# Test 5: Invalid values
write_memory(memory, 10, 300)
assert read_memory(memory, 10) == 25

print("All memory tests passed!")
