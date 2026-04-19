from collections import deque

def apply(s, a, b):
    res = ""
    i = 0
    n = len(s)
    la = len(a)

    while i < n:
        if s[i:i+la] == a:
            res += b
            i += la
        else:
            res += s[i]
            i += 1
    return res


while True:
    n = int(input())
    if n == 0:
        break

    rules = []
    for _ in range(n):
        a, b = input().split()
        rules.append((a, b))

    start = input().strip()
    target = input().strip()

    q = deque([(start, 0)])
    visited = set([start])
    ans = -1

    while q:
        cur, steps = q.popleft()

        if cur == target:
            ans = steps
            break

        if len(cur) > len(target):
            continue

        for a, b in rules:
            nxt = apply(cur, a, b)
            if nxt not in visited and len(nxt) <= len(target):
                visited.add(nxt)
                q.append((nxt, steps + 1))

    print(ans)