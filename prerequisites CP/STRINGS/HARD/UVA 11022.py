import sys
sys.setrecursionlimit(10000)

def solve(s):
    n = len(s)
    dp = [[0]*n for _ in range(n)]

    for i in range(n):
        dp[i][i] = 1

    for length in range(2, n+1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = length

            # split into two parts
            for k in range(i, j):
                dp[i][j] = min(dp[i][j], dp[i][k] + dp[k+1][j])

            # check repetition
            sub = s[i:j+1]
            l = len(sub)

            for k in range(1, l):
                if l % k == 0:
                    pattern = sub[:k]
                    if pattern * (l // k) == sub:
                        dp[i][j] = min(dp[i][j], dp[i][i+k-1])

    return dp[0][n-1]

while True:
    s = input().strip()
    if s == "*":
        break
    print(solve(s))