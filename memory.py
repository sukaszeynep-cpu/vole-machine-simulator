def create_memory():
    memory = [0] * 256
    return memory

def write_memory(memory, address, value):
    if 0 <= address < 256 and 0 <= value <= 255:
        memory[address] = value
    else:
        print("Invalid memory address or value!")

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

def read_program_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.readlines()
    except FileNotFoundError:
        print("File not found!")
        return None

def parse_program_lines(lines):
    if lines is None:
        return None
    
    memory = create_memory()
    errors = []
    for line_number, line in enumerate(lines, start=1):
        line = line.strip()
        line = line.split(";")[0].strip()

        if not line or line.startswith(";"):
            continue

        if ":" not in line:
            errors.append(f"Line {line_number}: Missing ':'")
            continue

        address_text, value_text = line.split(":", 1)
        try:
            address = int(address_text.strip(), 16)
            value = value_text.strip()

            if not (0 <= address <= 255):
                raise ValueError
            
            if len(value) == 4 and address == 255:
                raise ValueError

            if len(value) not in (2, 4):
                raise ValueError
            int(value, 16)
        except ValueError:
            errors.append(f"Line {line_number}: Invalid address or value")
            continue

        if len(value) == 4:
            write_memory(memory, address, int(value[:2], 16))
            write_memory(memory, address + 1, int(value[2:], 16))
        else:
            write_memory(memory, address, int(value, 16))

    if errors:
        for error in errors:
            print(error)
        return None

    return memory


    
           
