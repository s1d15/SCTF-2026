import random

fake_flag = "sctf{sixsevenSIXSEVEN6767}"
sorted_set_flag = sorted(set(fake_flag))
random.seed(67)
random.shuffle(sorted_set_flag)

def calc(user_input):
    file_data = open("sixseven.txt").read().splitlines()
    A, B = 1, 1
    CHECK_FLAG = True

    for user_chr in user_input:
        if user_chr not in sorted_set_flag:
            return False

        curr_idx_char = sorted_set_flag.index(user_chr) + 1
        C, D = (2, 0) if CHECK_FLAG else (0, 2)

        for _ in range(curr_idx_char):
            if file_data[B + D // 2][A + C // 2] == "7":
                return False

            A += C
            B += D

        CHECK_FLAG = not CHECK_FLAG

    return [A, B] == [247, 219]

print("good" if calc(input("flag: ")) else "bad")