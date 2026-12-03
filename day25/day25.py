
class Computer:

    def __init__(self, registers, program_counter, instructions):
        self.registers = registers.copy()
        self.program_counter = program_counter
        self.instructions = instructions.copy()
        self.prints = ""

    def get_value(self, x):
        if x in self.registers:
            return self.registers[x]
        return int(x)

    def cpy(self, x, y):
        if y in self.registers:
            self.registers[y] = self.get_value(x)
        self.program_counter += 1

    def inc(self, x):
        if x in self.registers:
            self.registers[x] += 1
        self.program_counter += 1

    def dec(self, x):
        if x in self.registers:
            self.registers[x] -= 1
        self.program_counter += 1

    def jnz(self, x, y):
        if self.get_value(x) != 0:
            self.program_counter += self.get_value(y)
        else:
            self.program_counter += 1

    def tgl(self, x):
        offset = self.get_value(x)
        target = self.program_counter + offset

        if 0 <= target < len(self.instructions):
            parsed = self.instructions[target].split()

            if len(parsed) == 2:
                if parsed[0] == "inc":
                    parsed[0] = "dec"
                else:
                    parsed[0] = "inc"

            elif len(parsed) == 3:
                if parsed[0] == "jnz":
                    parsed[0] = "cpy"
                else:
                    parsed[0] = "jnz"

            self.instructions[target] = " ".join(parsed)

        self.program_counter += 1

    def out(self, x):
        val = self.get_value(x)

        # Clock signal must alternate between 0 and 1
        if val not in (0, 1):
            return False

        if self.prints and str(val) == self.prints[-1]:
            return False

        self.prints += str(val)
        self.program_counter += 1

        return None

    def run_instruction(self):
        if not (0 <= self.program_counter < len(self.instructions)):
            return None

        parsed = self.instructions[self.program_counter].split()
        opcode = parsed[0]

        if opcode == "cpy":
            self.cpy(parsed[1], parsed[2])

        elif opcode == "inc":
            self.inc(parsed[1])

        elif opcode == "dec":
            self.dec(parsed[1])

        elif opcode == "jnz":
            self.jnz(parsed[1], parsed[2])

        elif opcode == "tgl":
            self.tgl(parsed[1])

        elif opcode == "out":
            return self.out(parsed[1])

        return None

    def run_program(self, min_output=100):
        while 0 <= self.program_counter < len(self.instructions):

            result = self.run_instruction()

            if result is False:
                return False

            if len(self.prints) >= min_output:
                return True

        return False


def main():
    with open("input.txt", "r") as file:
        instructions = file.read().splitlines()

    for a in range(100000000):

        computer = Computer(
            {"a": a, "b": 0, "c": 0, "d": 0},
            0,
            instructions
        )

        result = computer.run_program()

        if result:
            print("Found solution!")
            print("Initial register a:", a)
            print("Clock signal:", computer.prints)
            break


if __name__ == "__main__":
    main()
