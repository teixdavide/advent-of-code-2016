

def fill_disk(state : str, disk_size : int):

    while len(state) < disk_size:
        state = state + '0' + state[::-1].replace('1', 'x').replace('0', '1').replace('x', '0')

    return state[0:disk_size]

def calculate_checksum(state):
    while (len(state) % 2 == 0):
        new_state = ""
        for i in range(0, len(state), 2):
            pair = state[i:i+2]
            if (pair[0] == pair[1]):
                new_state += '1'
            else:
                new_state += '0'
        state = new_state
    return state

def solve(initial_state, disk_size):
    filled_disk = fill_disk(initial_state, disk_size)
    final_state = calculate_checksum(filled_disk)
    return final_state

def main():
    INI_STATE = '00101000101111010'
    LENGTH_PART_1 = 272
    LENGTH_PART_2 = 35651584
    
    print(f"PART 1: {solve(INI_STATE, LENGTH_PART_1)}")
    print(f"PART 2: {solve(INI_STATE, LENGTH_PART_2)}")

if __name__ == '__main__':
    main()