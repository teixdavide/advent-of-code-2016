def find_word(values, least_values = False):
    res = ""
    for i in range (len(values)):
        if least_values:
            most_common = min(values[i], key=values[i].get)
            res += most_common
        else:
            most_common = max(values[i], key=values[i].get)
            res += most_common  
    return res

def solve(filename, size = 8, least_values = False):
    values = [{} for _ in range(size)]

    with open(filename) as file:
        for line in file:
            line = line.strip()
            for i in range(size):
                char = line[i]
                values[i][char] = values[i].get(char, 0) + 1

    return find_word(values, least_values)


def main():
    print(f"Repetition Code: {solve("input.txt", 8, False)}")
    print(f"Inversed Repetition Code: {solve("input.txt", 8, True)}")

if __name__ == '__main__':
    main()