class Computer:

    def __init__(self, registers, program_counter, instructions):
        self.registers = registers
        self.program_counter = 0
        self.instructions = instructions

    def cpy(self, x, y):
        if x in self.registers.keys():
            self.registers[y] = self.registers[x]
        else:
            self.registers[y] = int(x)
        self.program_counter += 1

    def inc(self, x):
        self.registers[x] += 1
        self.program_counter += 1

    def dec(self, x):
        self.registers[x] -= 1
        self.program_counter += 1

    def jnz(self, x, y):
        if x in self.registers.keys():
            if (int(self.registers[x]) == 0):
                self.program_counter += 1
            else:
                self.program_counter += int(y)
        else:
            if int(x) == 0:
                self.program_counter += 1
            else:
                self.program_counter += int(y)
            

    def run_instruction(self):
        instruction = self.instructions[self.program_counter]
        parsed_instruction = instruction.split(" ")
        if parsed_instruction[0] == "cpy":
            self.cpy(parsed_instruction[1], parsed_instruction[2])
        elif parsed_instruction[0] == "jnz":
            self.jnz(parsed_instruction[1], parsed_instruction[2])
        elif parsed_instruction[0] == "inc":
            self.inc(parsed_instruction[1])
        elif parsed_instruction[0] == "dec":
            self.dec(parsed_instruction[1])

    def run_program(self):
        while (self.program_counter < len(self.instructions)):
            self.run_instruction()
        return self.registers


def main():
    with open("input.txt", "r") as file:
        instructions = file.read().splitlines()

    computer_initially_zero = Computer(
        {"a": 0, "b": 0, "c": 0, "d": 0},
        0,
        instructions
    )

    computer_initially_one = Computer(
        {"a": 0, "b": 0, "c": 1, "d": 0},
        0,
        instructions
    )

    print("Results for computer with register c initially set to 0:")
    print(computer_initially_zero.run_program())

    print("\nResults for computer with register c initially set to 1:")
    print(computer_initially_one.run_program())


if __name__ == "__main__":
    main()