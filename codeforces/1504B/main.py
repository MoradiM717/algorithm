import sys


def read():
    data = sys.stdin.buffer.read().decode().split()
    it = iter(data)
    t = int(next(it))
    tests = []
    for _ in range(t):
        tests.append((int(next(it)), next(it), next(it)))
    return tests


def find_flipables(l: int, a: str) -> set[int]:
    res = set()
    balance = 0
    for i in range(l):
        if a[i] == "1":
            balance += 1
        else:
            balance -= 1
        if balance == 0:
            res.add(i)
    return res


def solution(l: int, a: str, b: str):
    if a == b:
        return "YES"
    flipables = find_flipables(l, a)
    if not flipables:
        return "NO"
    flipped = False
    for i in range(l - 1, -1, -1):
        needs_flip = a[i] == b[i] if flipped else a[i] != b[i]
        if needs_flip:
            if i in flipables:
                flipped = not flipped
            else:
                return "NO"
    return "YES"


tests = read()
for t in tests:
    print(solution(*t))
