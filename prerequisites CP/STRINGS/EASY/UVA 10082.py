keyboard = "`1234567890-=QWERTYUIOP[]\\ASDFGHJKL;'ZXCVBNM,./"

while True:
    try:
        s = input()
        result = ""

        for ch in s:
            if ch == " ":
                result += " "
            else:
                result += keyboard[keyboard.index(ch) - 1]

        print(result)

    except EOFError:
        break