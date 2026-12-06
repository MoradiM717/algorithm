import sys
from collections import defaultdict

INPUT = sys.stdin.readline


def read():
    tc_count = int(INPUT())
    test_cases = [_ for _ in range(tc_count)]
    for i in range(tc_count):
        n = int(INPUT())
        schools = [int(v) for v in INPUT().split()]
        skills = [int(v) for v in INPUT().split()]
        test_cases[i] = (n, schools, skills)
    return test_cases


def solution(n: int, schools: list[int], skills: list[int]):
    mapper = defaultdict(list)
    tool = {}

    for sc, sk in zip(schools, skills):
        mapper[sc].append(sk)

    for key in mapper.keys():
        mapper[key].sort(reverse=True)
        tool[key] = [0 for _ in range(len(mapper[key]))]

    for key, sorted_list in mapper.items():
        if not sorted_list:
            continue
        tool[key][0] = sorted_list[0]
        for i in range(1, len(sorted_list)):
            tool[key][i] = sorted_list[i] + tool[key][i - 1]

    results = [0 for _ in range(n)]

    for key in mapper.keys():
        size = len(tool[key])
        for i in range(1, size + 1):
            mod = size % i
            results[i - 1] += tool[key][-1 - mod]

    print(" ".join([str(v) for v in results]))


test_cases = read()
for tc in test_cases:
    solution(*tc)
