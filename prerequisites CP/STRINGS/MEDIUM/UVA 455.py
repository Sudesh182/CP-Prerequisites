t = int(input())

for tc in range(t):
    input()  # blank line
    s = input().strip()
    n = len(s)

    for k in range(1, n + 1):
        if n % k == 0 and s == s[:k] * (n // k):
            print(k)
            break

    if tc != t - 1:
        print()