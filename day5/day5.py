import hashlib
PASSWORD_FLAG = "00000"


def find_password(door_id, read_position = True):
    start_index = 0
    final_password = ["_"] * 8
    password_index = 0

    while ("_" in final_password):
        index_id = door_id + str(start_index)
        hash = hashlib.md5(index_id.encode()).hexdigest()

        if (hash[0:5] == PASSWORD_FLAG):
            if (not read_position):
                print("".join(final_password))
                final_password[password_index] = hash[5]
                password_index += 1
            elif (hash[5].isdigit() and 
                  int(hash[5]) >= 0 and 
                  int(hash[5]) <= 7 and 
                  final_password[int(hash[5])] == "_"):
                
                print("".join(final_password))
                password_index = int(hash[5])
                final_password[password_index] = hash[6]

        start_index += 1
    print("".join(final_password))

    return "".join(final_password)


def main():
    answer_part1 = find_password("wtnhxymk", False)
    print(f"Final Answer for Part 1: {answer_part1}")
    answer_part2 = find_password("wtnhxymk", True)
    print(f"Final Answer for Part 2: {answer_part2}")


if __name__ == '__main__':
    main()