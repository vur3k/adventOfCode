from sys import stdin

if __name__ == '__main__':
    trees = set()
    ln = stdin.readlines()
    for y, row in enumerate(ln):
        for x, field in enumerate(row):
            if field == '#':
                trees.add((x, y))

    # Task I.
    # h = len(ln)
    # w = max(len(l) for l in ln)
    # max_side = min(w, h) - 1

    count = 0

    # for x, y in trees:
    #     for d in range(1, max_side + 1):
    #         if (x + d, y) in trees and (x, y + d) in trees and (x + d, y + d) in trees:
    #             count += 1
    # print(count)

    # Task II.

    for ax, ay in trees:
        for bx, by in trees:
            if (ax, ay) == (bx, by):
                continue
            dx = bx - ax
            dy = by - ay
            if (bx - dy, by + dx) in trees and (ax - dy, ay + dx) in trees:
                count += 1

    print(count // 4)
