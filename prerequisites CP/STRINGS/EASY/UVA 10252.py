from collections import Counter

while True:
    try:
        a = input().strip()
        b = input().strip()

        ca = Counter(a)
        cb = Counter(b)

        result = ""

        for ch in sorted(ca.keys()):
            if ch in cb:
                result += ch * min(ca[ch], cb[ch])

        print(result)

    except EOFError:
        break