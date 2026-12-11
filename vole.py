
import sys
from memory import read_program_file, parse_program_lines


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

        if start_index + 1 < len(sys.argv):
            try:
                start_address = int(sys.argv[start_index + 1], 16)

                if not (0 <= start_address <= 255):
                    print("Invalid start address!")
                    return

            except ValueError:
                print("Invalid start address!")
                return
        else:
            print("Please provide a start address.")
            return

    print("Start address:", start_address)
    
    lines = read_program_file(filename)

    if lines is None:
        return

    memory = parse_program_lines(lines)

    if memory is None:
        print("Program contains errors. Memory was not loaded.")
        return

    print("Program loaded successfully!")


if __name__ == "__main__":
    main()

