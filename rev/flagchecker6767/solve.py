import random
from collections import deque

grid = open("sixseven.txt").read().splitlines()
fake_flag = 'sctf{sixsevenSIXSEVEN6767}'
sorted_set_flag = sorted(set(fake_flag))
random.seed(67)
random.shuffle(sorted_set_flag)

H, W = len(grid), len(grid[0])

def valid_move(A, B, parity, steps):
    C, D = (2, 0) if parity else (0, 2)
    a, b = A, B
    for _ in range(steps):
        if grid[b + D // 2][a + C // 2] == '7':
            return None
        a += C
        b += D
        if not (0 <= b < H and 0 <= a < W):
            return None
        
    return a, b

start = (1, 1, True)
target = (247, 219)

queue = deque([(1, 1, True, "")])
visited = set([1, 1, True])

while queue:
    A, B, parity, path = queue.popleft()
    if (A, B) == target:
        print(f'FLAG: {path}')
        break
    for i, ch in enumerate(sorted_set_flag):
        steps = i + 1
        result = valid_move(A, B, parity, steps)
        if result is None:
            continue
        a, b = result
        new_state = (a, b, not parity)

        if new_state in visited:
            continue

        visited.add(new_state)
        queue.append((a, b, not parity, path + ch))