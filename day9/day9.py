def read_tape(tape, is_recursive = False):
    state = "reading"
    final_string = ""
    number_1, number_2 = "", ""
    number_of_letters, number_of_times = 0, 0

    while len(tape) > 0:
        char = tape[0]

        if state == "reading":
            if char == '(':
                state = "number_1"
            else:
                final_string += char
            tape = tape[1:]
            continue

        if state == "number_1":
            if char == 'x':
                state = "number_2"
                number_of_letters = int(number_1)
                number_1 = ""
            else:
                number_1 += char
            tape = tape[1:]
            continue

        if state == "number_2":
            if char == ')':
                state = "copying"
                number_of_times = int(number_2)
                number_2 = ""
            else:
                number_2 += char
            tape = tape[1:]
            continue

        if state == "copying":
            substring = tape[:number_of_letters]

            if (is_recursive):
                final_string += read_tape(substring) * number_of_times
            else:
                final_string += substring * number_of_times

            tape = tape[number_of_letters:]
            state = "reading"
            continue

    return final_string



def main():
    with open("input.txt", "r") as file:
        tape = file.readline().strip()

    print("Final Length of the Tape - Part 1:", len(read_tape(tape, False)))
    print("Final Length of the Tape - Part 2:", len(read_tape(tape, True)))


if __name__ == "__main__":
    main()