def create_memory():
    memory = [0] * 256
    return memory
def create_memory():
    memory = [0] * 256
    return memory

def write_memory(memory, address, value):
   if 0 <= address < 256:
        memory[address] = value
   else :
        print("Invalid memory address!")

def read_memory(memory, address):
    if 0 <= address < 256:
        return memory[address]
    else:
        print("Invalid memory address!")
        return None