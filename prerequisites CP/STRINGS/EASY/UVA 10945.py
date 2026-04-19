while True:
    s = input()
    if s == "DONE":
        break

    cleaned = ""
    for ch in s:
        if ch.isalpha():
            cleaned += ch.lower()

    if cleaned == cleaned[::-1]:
        print("You won't be eaten!")
    else:
        print("Uh oh..")