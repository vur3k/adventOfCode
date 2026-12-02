from sys import stdin

ELEMS = ('r', 'o', 'y', 'g', 'b', 'v')

OPTIMAL_ORDER = ELEMS[:1] + ELEMS[:0:-1]
ELEM_CNT = len(ELEMS)
START_STATE = 'r'


def init_map() -> dict[tuple[str, str], int]:
    tmp = {}

    for idx, x in enumerate(ELEMS):
        ptr = idx
        offset = 0

        while ptr < ELEM_CNT:
            tmp[x, ELEMS[ptr]] = offset
            tmp[ELEMS[ptr], x] = ELEM_CNT - offset
            ptr += 1
            offset += 1

    return tmp


def calc_route(costs: dict[tuple[str, str], int], state: str) -> int:
    cost = 0

    # Task I.
    # for r in stdin.read():

    # Task II.
    ln = sorted(stdin.readline(), key=lambda e: OPTIMAL_ORDER.index(e))

    for r in ln:
        cost += costs[state, r]
        state = r

    return cost


if __name__ == '__main__':
    map_dict = init_map()

    print(calc_route(map_dict, START_STATE))
