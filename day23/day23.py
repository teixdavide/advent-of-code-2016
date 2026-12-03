
class Computer:

    def __init__(self, registers, program_counter, instructions):
        self.registers = registers
        self.program_counter = program_counter
        self.instructions = instructions

    def get_value(self, x):
        if x in self.registers:
            return self.registers[x]
        return int(x)

    def cpy(self, x, y):
        # Invalid destinations are ignored.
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

    def optimize(self):
        pc = self.program_counter
        instructions = self.instructions

        # Multiplication:
        # cpy b c
        # inc a
        # dec c
        # jnz c -2
        # dec d
        # jnz d -5
        if pc == 4:
            pattern = [
                "cpy b c",
                "inc a",
                "dec c",
                "jnz c -2",
                "dec d",
                "jnz d -5"
            ]

            if instructions[pc:pc+6] == pattern:
                b = self.registers["b"]
                d = self.registers["d"]

                if b > 0 and d > 0:
                    self.registers["a"] += b * d
                    self.registers["c"] = 0
                    self.registers["d"] = 0
                    self.program_counter += 6
                    return True

        # Secondary loop:
        # cpy b c
        # cpy c d
        # dec d
        # inc c
        # jnz d -2
        if pc == 11:
            pattern = [
                "cpy b c",
                "cpy c d",
                "dec d",
                "inc c",
                "jnz d -2"
            ]

            if instructions[pc:pc+5] == pattern:
                b = self.registers["b"]

                if b > 0:
                    self.registers["c"] = 2 * b
                    self.registers["d"] = 0
                    self.program_counter += 5
                    return True

        # Final multiplication, after tgl has modified
        # the instructions:
        # inc a
        # dec d
        # jnz d -2
        # dec c
        # jnz c -5
        if pc == 21:
            pattern = [
                "inc a",
                "dec d",
                "jnz d -2",
                "dec c",
                "jnz c -5"
            ]

            if instructions[pc:pc+5] == pattern:
                c = self.registers["c"]
                d = self.registers["d"]

                if c > 0 and d > 0:
                    self.registers["a"] += c * d
                    self.registers["c"] = 0
                    self.registers["d"] = 0
                    self.program_counter += 5
                    return True

        return False

    def run_instruction(self):
        # Try optimizations before executing individual instructions.
        if self.optimize():
            return

        instruction = self.instructions[self.program_counter]
        parsed = instruction.split()

        op = parsed[0]

        if op == "cpy":
            self.cpy(parsed[1], parsed[2])
        elif op == "inc":
            self.inc(parsed[1])
        elif op == "dec":
            self.dec(parsed[1])
        elif op == "jnz":
            self.jnz(parsed[1], parsed[2])
        elif op == "tgl":
            self.tgl(parsed[1])

    def run_program(self):
        while 0 <= self.program_counter < len(self.instructions):
            self.run_instruction()

        return self.registers

def main():
    with open("input.txt", "r") as file:
        instructions = file.read().splitlines()

    # Part 1
    computer_part1 = Computer(
        {"a": 7, "b": 0, "c": 0, "d": 0},
        0,
        instructions.copy()
    )

    print("Part 1:", computer_part1.run_program())

    # Part 2
    computer_part2 = Computer(
        {"a": 12, "b": 0, "c": 0, "d": 0},
        0,
        instructions.copy()
    )

    print("Part 2:", computer_part2.run_program())


if __name__ == "__main__":
    main()
