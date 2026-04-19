keyboard = "`1234567890-=QWERTYUIOP[]\\ASDFGHJKL;'ZXCVBNM,./"

while True:
    try:
        line = input()
        result = ""

        for ch in line:
            if ch == " ":
                result += " "
            else:
                index = keyboard.find(ch)
                result += keyboard[index - 2]

        print(result)

    except EOFError:
        break