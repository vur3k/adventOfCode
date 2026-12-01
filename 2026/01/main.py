from sys import stdin
from collections import Counter, deque


if __name__ == '__main__':
    ls = deque()
    for ln in stdin:
        ls.append(int(ln.strip()))

    # Task I.
    # tmp = Counter(ls).most_common(3)
    
    # Task II.
    tmp = Counter(ls).most_common()[-3:]
    
    val = tmp[0][0]
    val *= tmp[1][0]
    val *= tmp[2][0]

    print(val)
