import sys


def read():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    t = int(next(it))
    test_cases = []
    for _ in range(t):
        n, d, h = int(next(it)), int(next(it)), int(next(it))
        ys = [int(next(it)) for _ in range(n)]
        test_cases.append((d, h, ys))
    return test_cases


def solution(d: int, h: int, ys: list[int]):
    ys.sort()
    total = 0.0
    THE_WHOLE_VALUE = d * h / 2
    total += THE_WHOLE_VALUE
    for i in range(0, len(ys) - 1):
        diff = ys[i + 1] - ys[i]
        if diff < h:
            total += (1 - (((h - diff) / h) ** 2)) * THE_WHOLE_VALUE
        else:
            total += THE_WHOLE_VALUE
    return print(f"{total:.7f}")


tcs = read()
for tc in tcs:
    solution(*tc)
