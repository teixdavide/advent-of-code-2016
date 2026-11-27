import re 

class Disc:

    def __init__(self, size, position):
        self.size = size
        self.position = position

    def predict(self, n):
        return (self.position + n) % self.size


def solve(discs: list[Disc]):
    t = 0

    while True:
        aligned = True

        for i, disc in enumerate(discs):
            if disc.predict(t + i + 1) != 0:
                aligned = False
                break

        if aligned:
            return t

        t += 1


def build_discs(filename="input.txt"):
    discs = []

    with open(filename, "r") as file:
        for line in file:
            match = re.search(
                r"Disc #\d+ has (\d+) positions; at time=0, it is at position (\d+)",
                line
            )

            if match:
                size = int(match.group(1))
                position = int(match.group(2))

                discs.append(Disc(size, position))

    return discs

def main():
    discs = build_discs("input.txt")
    EXTRA_DISC = Disc(11, 0)

    print(f"Part 1: {solve(discs)}")
    print(f"Part 2: {solve(discs + [EXTRA_DISC])}")


if __name__ == "__main__":
    main()