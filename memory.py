def is_hex(text):
    for character in text:
        if character not in "0123456789ABCDEFabcdef":
            return False
    return True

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
    except UnicodeDecodeError:
        print("File encoding error!")
        return None

def load_program_to_memory(lines):
    if lines is None:
        return None

    memory = create_memory()
    errors = []
    line_number = 0

    for line in lines:
        line_number = line_number + 1

        line = line.strip()
        line = line.split(";")[0].strip()

        if line == "":
            continue

        if ":" not in line:
            errors.append("Line " + str(line_number) + ": missing ':' in '" + line + "'")
            continue

        address_text, value_text = line.split(":", 1)
        value = value_text.strip()
        address_text = address_text.strip()

        if not is_hex(address_text) or not is_hex(value):
            errors.append("Line " + str(line_number) + ": invalid hex value '" + line + "'")
            continue

        if len(address_text) != 2:
            errors.append("Line " + str(line_number) + ": invalid address '" + line + "'")
            continue

        if len(value) != 2 and len(value) != 4:
            errors.append("Line " + str(line_number) + ": invalid value '" + line + "'")
            continue

        address = int(address_text, 16)

        if len(value) == 4 and address == 255:
            errors.append("Line " + str(line_number) + ": address out of range '" + line + "'")
            continue

        if len(value) == 4:
            write_memory(memory, address, int(value[:2], 16))
            write_memory(memory, address + 1, int(value[2:], 16))
        else:
            write_memory(memory, address, int(value, 16))

    if len(errors) > 0:
        print("LOAD ERRORS:")
        for error in errors:
            print(error)
        print(str(len(errors)) + " error(s) found. Program not run.")
        return None

    return memory

def load(memory, registers, r, address):
    registers[r] = read_memory(memory, address)
def load_immediate(registers, r, value):
    registers[r] = value
def store(memory, registers, r, address):
    write_memory(memory, address, registers[r])
def indirect_load(memory, registers, r, s):
    address = registers[s]
    registers[r] = read_memory(memory, address)
def indirect_store(memory, registers, r, s):
    address = registers[s]
    write_memory(memory, address, registers[r])
def output(registers, r, mode, float8_handler=None):
    value = registers[r]

    if mode == 0:
        return format(value, "02X")

    elif mode == 1:
        if value >= 128:
            value = value - 256
        return str(value)

    elif mode == 2:
        return chr(value)

    elif mode == 3:
        return str(float8_handler.float_to_decimal(value))
           
