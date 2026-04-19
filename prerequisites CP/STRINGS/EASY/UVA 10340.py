while True:
    try:
        s, t = input().split()
        
        i = 0  # pointer for s

        for ch in t:
            if i < len(s) and ch == s[i]:
                i += 1

        if i == len(s):
            print("Yes")
        else:
            print("No")

    except EOFError:
        break