import sys


def read():
    data = sys.stdin.buffer.read().decode().splitlines()
    it = iter(data)
    t = int(next(it))
    lines = []
    for _ in range(t):
        lines.append(next(it))
    return lines


class Tree:
    def __init__(self, name: str):
        self.name = name
        self.children: list = []
        self.depth = 1

    def add(self, child: "Tree"):
        self.children.append(child)


def solution(logs: list[str]):
    parents: dict[str, Tree] = {}
    for log in logs:
        child, _, parent = (log.lower()).split()
        if not parent in parents:
            new_parent = Tree(parent)
            parents[parent] = new_parent
        new_child = Tree(child)
        parents[parent].add(new_child)
        new_child.depth = parents[parent].depth + 1
        parents[child] = new_child
    return max(parents.values(), key=lambda p: p.depth).depth


print(solution(read()))
