import re


class BalanceBots:
    def __init__(self):
        self.bots = {}
        self.outputs = {}
        self.instructions = {}

    def give(self, target_type, target_id, value):
        if target_type == "bot":
            self.bots.setdefault(target_id, []).append(value)
        else:
            self.outputs.setdefault(target_id, []).append(value)

    def process(self, compared_low=17, compared_high=61):
        compared_bot = None

        while True:
            ready = next((bot for bot, values in self.bots.items()
                          if len(values) == 2 and bot in self.instructions), None)
            if ready is None:
                break

            low, high = sorted(self.bots[ready])
            if low == compared_low and high == compared_high:
                compared_bot = ready

            instruction = self.instructions[ready]
            self.bots[ready] = []
            self.give(instruction[0], instruction[1], low)
            self.give(instruction[2], instruction[3], high)

        return compared_bot


def solve(filename, compared_low=17, compared_high=61):
    factory = BalanceBots()

    with open(filename) as file:
        for line in file:
            line = line.strip()

            value_match = re.match(r"value (\d+) goes to bot (\d+)", line)
            if value_match:
                value, bot = map(int, value_match.groups())
                factory.give("bot", bot, value)
                continue

            instruction_match = re.match(
                r"bot (\d+) gives low to (bot|output) (\d+) and high to (bot|output) (\d+)",
                line,
            )
            if instruction_match:
                bot, low_type, low_id, high_type, high_id = instruction_match.groups()
                factory.instructions[int(bot)] = (
                    low_type, int(low_id), high_type, int(high_id)
                )

    compared_bot = factory.process(compared_low, compared_high)

    result_part_2 = (
        factory.outputs.get(0, [1])[0]
        * factory.outputs.get(1, [1])[0]
        * factory.outputs.get(2, [1])[0]
    )

    return compared_bot, result_part_2


def main():
    bot, output_product = solve("input.txt")
    print(f"Bot responsible: {bot}")
    print(f"Product of outputs 0, 1 and 2: {output_product}")


if __name__ == "__main__":
    main()
