import sys


def read():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    t = int(next(it))
    test_cases = []
    for _ in range(t):
        test_cases.append(next(it).decode("utf-8"))
    return test_cases


def solution(s: str):
    n = len(s)
    if s == "1" * n:
        print(f"1 {n} {n} {n}")
        return
    elif s == "0" * len(s):
        print(f"1 {n} {1} {n}")
        return

    first_0_index = s.find("0")
    s_value = int(s, 2)
    r = len(s) - first_0_index
    max_value = 0
    first = f"1 {n}"
    second = ""
    for i in range(first_0_index):
        xor = s_value ^ int(s[i : i + r], 2)
        if max_value < xor:
            second = f" {i + 1} {i + r}"
            max_value = xor
    print(first + second)


tcs = read()
for tc in tcs:
    solution(tc)
