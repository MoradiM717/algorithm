import sys


def read():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    t = int(next(it))
    test_cases = []
    for _ in range(t):
        n = int(next(it))
        nums = []
        for _ in range(n):
            nums.append(int(next(it)))
        test_cases.append(nums)
    return test_cases


def apply(nums: list[int], idx: int, k: int = 1) -> bool:
    nums[idx] -= 2 * k
    nums[idx - 1] -= 1 * k
    nums[idx + 1] -= 1 * k
    return any(v < 0 for v in (nums[idx], nums[idx - 1], nums[idx + 1]))


def solution(nums: list[int]):
    n = len(nums)
    for i in range(0, n - 2):
        if nums[i] == 0:
            continue
        if apply(nums, i + 1, nums[i]):
            return "NO"
    return "YES" if nums[n - 1] == 0 and nums[n - 2] == 0 else "NO"


tcs = read()
for tc in tcs:
    print(solution(tc))
