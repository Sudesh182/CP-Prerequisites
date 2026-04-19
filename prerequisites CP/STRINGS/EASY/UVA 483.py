while True:
    try:
        line = input()
        words = line.split(" ")
        
        result = []
        for w in words:
            result.append(w[::-1])
        
        print(" ".join(result))
    except EOFError:
        break