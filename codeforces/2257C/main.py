import sys
from collections import Counter

INPUT = sys.stdin.readline


def read():
    tc_count = int(INPUT())
    test_cases = [_ for _ in range(tc_count)]
    for i in range(tc_count):
        n = int(INPUT())
        children = [int(v) for v in INPUT().split()]
        m = int(INPUT())
        dams = [int(v) for v in INPUT().split()]
        test_cases[i] = (n, children, m, dams)
    return test_cases


def solution(n: int, children: list[int], m: int, dams: list[int]):
    free = min(dams)
    ans = []
    for d in dams:
        if d != free:
            ans.append(d)
    a, b = m - 1, " ".join([str(v) for v in ans])
    print(f"{a} {b}")


test_cases = read()
for tc in test_cases:
    solution(*tc)
