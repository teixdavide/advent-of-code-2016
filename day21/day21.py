
class ScrambledLEtters:

    def __init__(self, letters: str):
        self.letters = letters

    def swap_positions(self, position_1, position_2):
        letters = list(self.letters)
        letters[position_1], letters[position_2] = letters[position_2], letters[position_1]
        self.letters = ''.join(letters)

    def swap_letters(self, letter_1, letter_2):
        letters = list(self.letters)
        for i in range(len(letters)):
            if letters[i] == letter_1:
                letters[i] = letter_2
            elif letters[i] == letter_2:
                letters[i] = letter_1
        self.letters = ''.join(letters)

    def rotate_left(self, steps):
        steps %= len(self.letters)
        self.letters = self.letters[steps:] + self.letters[:steps]

    def rotate_right(self, steps):
        steps %= len(self.letters)
        if steps:
            self.letters = self.letters[-steps:] + self.letters[:-steps]

    def rotate_based_on_position(self, letter):
        index = self.letters.index(letter)
        steps = 1 + index
        if index >= 4:
            steps += 1
        self.rotate_right(steps)

    def reverse_position_through(self, ini, end):
        letters = list(self.letters)
        letters[ini:end + 1] = letters[ini:end + 1][::-1]
        self.letters = ''.join(letters)

    def move_position_to(self, ini, end):
        letters = list(self.letters)
        letter = letters.pop(ini)
        letters.insert(end, letter)
        self.letters = ''.join(letters)

    # INVERSE OPERATIONS FOR PART 2

    def unrotate_based_on_position(self, letter):
        original = self.letters

        # Try every possible left rotation.
        for steps in range(len(original)):
            candidate = original[steps:] + original[:steps]

            self.letters = candidate
            self.rotate_based_on_position(letter)

            if self.letters == original:
                self.letters = candidate
                return

        self.letters = original
        raise ValueError(
            f"Could not reverse rotation based on {letter}"
        )

    def apply_instruction(self, line, reverse=False):
        parts = line.split()

        if parts[0] == "swap":

            if parts[1] == "letter":
                self.swap_letters(parts[2], parts[5])

            elif parts[1] == "position":
                self.swap_positions(int(parts[2]), int(parts[5]))

        elif parts[0] == "move":

            ini = int(parts[2])
            end = int(parts[5])

            if reverse:
                self.move_position_to(end, ini)
            else:
                self.move_position_to(ini, end)

        elif parts[0] == "rotate":

            if parts[1] == "left":
                steps = int(parts[2])

                if reverse:
                    self.rotate_right(steps)
                else:
                    self.rotate_left(steps)

            elif parts[1] == "right":
                steps = int(parts[2])

                if reverse:
                    self.rotate_left(steps)
                else:
                    self.rotate_right(steps)

            elif parts[1] == "based":
                if reverse:
                    self.unrotate_based_on_position(parts[6])
                else:
                    self.rotate_based_on_position(parts[6])

        elif parts[0] == "reverse":
            self.reverse_position_through(
                int(parts[2]),
                int(parts[4])
            )



def main():

    filename = "input.txt"
    initial_password = "abcdefgh"
    scrambled_password = "fbgdceah"

    with open(filename, "r") as file:
        instructions = [line.strip() for line in file if line.strip()]

    # Part 1
    password = ScrambledLEtters(initial_password)

    for instruction in instructions:
        password.apply_instruction(instruction)

    print("Part 1 - Scrambled password:", password.letters)

    # Part 2
    password = ScrambledLEtters(scrambled_password)

    for instruction in reversed(instructions):
        password.apply_instruction(instruction, reverse=True)

    print("Part 2 - Original password:", password.letters)



if __name__ == "__main__":
    main()
