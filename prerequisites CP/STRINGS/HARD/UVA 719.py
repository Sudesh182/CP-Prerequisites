def booth(s):
    s2 = s + s
    n = len(s)
    i, j, k = 0, 1, 0

    while i < n and j < n and k < n:
        if s2[i + k] == s2[j + k]:
            k += 1
        else:
            if s2[i + k] > s2[j + k]:
                i = i + k + 1
                if i <= j:
                    i = j + 1
            else:
                j = j + k + 1
                if j <= i:
                    j = i + 1
            k = 0

    return min(i, j)

t = int(input())

for _ in range(t):
    s = input().strip()
    pos = booth(s)
    print(pos + 1)