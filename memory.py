def create_memory():
    memory = [0] * 256
    return memory


def write_memory(memory, address, value):
    if 0 <= address < 256:
        memory[address] = value
    else:
        print("Invalid memory address!")


def read_memory(memory, address):
    if 0 <= address < 256:
        return memory[address]
    else:
        print("Invalid memory address!")
        return None


def display_memory(memory):
    print("Memory contents:")
    for address in range(256):
        if memory[address] != 0:
            print(address, ":", memory[address])