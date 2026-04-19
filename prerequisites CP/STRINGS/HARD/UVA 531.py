while True:
    try:
        # read first text
        a = []
        while True:
            line = input().strip()
            if line == "#":
                break
            a += line.split()

        # read second text
        b = []
        while True:
            line = input().strip()
            if line == "#":
                break
            b += line.split()

        n, m = len(a), len(b)

        # LCS DP
        dp = [[0]*(m+1) for _ in range(n+1)]

        for i in range(n-1, -1, -1):
            for j in range(m-1, -1, -1):
                if a[i] == b[j]:
                    dp[i][j] = 1 + dp[i+1][j+1]
                else:
                    dp[i][j] = max(dp[i+1][j], dp[i][j+1])

        # reconstruct LCS
        i = j = 0
        res = []
        while i < n and j < m:
            if a[i] == b[j]:
                res.append(a[i])
                i += 1
                j += 1
            elif dp[i+1][j] >= dp[i][j+1]:
                i += 1
            else:
                j += 1

        print(" ".join(res))

    except EOFError:
        break