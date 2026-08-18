def decrypt(text, shift):
    result = ""
    for char in text:
        if (char == "-"):
            result += "-"
        elif char.isalpha():
            result += chr((ord(char.lower()) - ord('a') + shift) % 26 + ord('a'))
        else:
            result += char

    return result


def is_real_room(room):
    room, checksum = room.split("[")
    room = room.split("-")

    sector_id = room[-1]
    room = room[0:len(room) - 1]
    room = "-".join(room)

    checksum = checksum[0:len(checksum) - 2]

    letter_count = dict()
    for letter in room:
        if (letter == "-"):
            continue
        if letter not in letter_count.keys():
            letter_count[letter] = 0
        letter_count[letter] += 1

    sorted_letter_count = dict(sorted(letter_count.items(), key=lambda item: (-item[1], item[0])))
    first_5 = list(sorted_letter_count)[:5]
    result = "".join(first_5)

    if (result == checksum):
        decrypted_string = decrypt(room, int(sector_id))
        return decrypted_string, int(sector_id)

    return "", 0

def solve(filename, secret_string):
    sum = 0
    secret_id = 0
    with open(filename) as file:
        for line in file:
            decrypted, id = is_real_room(line)
            sum += id
            if (decrypted == secret_string):
                secret_id = id

    return sum, secret_id

def main():
    sum_ids, secret_id = solve("input.txt", "northpole-object-storage")
    print(f"IDs Sum: {sum_ids}")
    print(f"Secred ID: {secret_id}")

if __name__ == '__main__':
    main()