t = int(input())

for case in range(1, t+1):
    n, p, q = map(int, input().split())

    prince = list(map(int, input().split()))
    princess = list(map(int, input().split()))

    # map prince values to index
    pos = {value: i for i, value in enumerate(prince)}

    # convert princess sequence to indices (only common elements)
    seq = []
    for x in princess:
        if x in pos:
            seq.append(pos[x])

    # LIS on seq
    import bisect
    lis = []

    for x in seq:
        i = bisect.bisect_left(lis, x)
        if i == len(lis):
            lis.append(x)
        else:
            lis[i] = x

    print(f"Case {case}: {len(lis)}")