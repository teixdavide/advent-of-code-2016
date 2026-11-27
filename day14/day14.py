
import hashlib
from functools import lru_cache


@lru_cache(maxsize=2048)
def stretched_hash(value, salt, n_extra_hashings=0):
    md5_hash = hashlib.md5(
        (salt + str(value)).encode()
    ).hexdigest()

    for _ in range(n_extra_hashings):
        md5_hash = hashlib.md5(md5_hash.encode()).hexdigest()

    return md5_hash


def has_triplet(key):
    for i in range(len(key) - 2):
        if key[i] == key[i+1] == key[i+2]:
            return key[i]
    return None


def next_keys(index, salt, char, n_hashings):
    target = char * 5

    for i in range(index + 1, index + 1001):
        if target in stretched_hash(i, salt, n_hashings):
            return True

    return False


def valid_key(key, index, salt, n_hashings):
    char = has_triplet(key)

    if char is None:
        return False

    return next_keys(index, salt, char, n_hashings)


def solve(salt, nth_value, n_hashings=0):
    index = 0
    keys = []

    while len(keys) < nth_value:
        md5_hash = stretched_hash(index, salt, n_hashings)

        if valid_key(md5_hash, index, salt, n_hashings):
            keys.append(index)

        index += 1

    return keys


def main():
    SALT = "zpqevtbw"
    N_KEYS = 64
    N_TIMES = 2016

    print("Part 1:", solve(SALT, N_KEYS, 0)[-1])
    print("Part 2:", solve(SALT, N_KEYS, N_TIMES)[-1])


if __name__ == "__main__":
    main()

