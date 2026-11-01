import re

def is_abba(substring):
    for i in range(len(substring) - 3):
        if (substring[i] == substring[i + 3]
                and substring[i + 1] == substring[i + 2]
                and substring[i] != substring[i + 1]):
            return True
    return False


def valid_ipv7(ipv7_code):
    no_abba_values = re.findall(r'\[([^\]]*)\]', ipv7_code)
    abba_values = re.split(r'\[[^\]]*\]', ipv7_code)

    has_no_abba = all(not is_abba(v) for v in no_abba_values)
    has_abba_value = any(is_abba(v) for v in abba_values)

    return has_no_abba and has_abba_value


def get_aba_values(substring):
    values = []

    for i in range(len(substring) - 2):
        if (substring[i] == substring[i + 2]
                and substring[i] != substring[i + 1]):
            values.append(substring[i:i + 3])

    return values


def valid_aba(ipv7_code):
    no_abba_values = re.findall(r'\[([^\]]*)\]', ipv7_code)
    abba_values = re.split(r'\[[^\]]*\]', ipv7_code)

    abas = []
    for v in abba_values:
        abas.extend(get_aba_values(v))

    for aba in abas:
        bab = aba[1] + aba[0] + aba[1]

        for v in no_abba_values:
            if bab in v:
                return True

    return False


def solve(filename, part=1):
    count = 0

    with open(filename) as file:
        for line in file:
            line = line.strip()

            if part == 1 and valid_ipv7(line):
                count += 1
            elif part == 2 and valid_aba(line):
                count += 1

    return count


def main():
    print(f"Part 1: {solve('input.txt', 1)}")
    print(f"Part 2: {solve('input.txt', 2)}")


if __name__ == '__main__':
    main()