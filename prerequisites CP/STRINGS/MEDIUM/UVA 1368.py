t = int(input())

for _ in range(t):
    n, m = map(int, input().split())
    dna = [input().strip() for _ in range(n)]

    result = ""
    hamming = 0

    for i in range(m):
        count = {'A':0, 'C':0, 'G':0, 'T':0}

        for j in range(n):
            count[dna[j][i]] += 1

        best = sorted(count.items(), key=lambda x: (-x[1], x[0]))[0][0]
        result += best

        hamming += n - count[best]

    print(result)
    print(hamming)