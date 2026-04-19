def make_palindrome(s):
    for i in range(len(s)):
        t = s[i:]
        if t == t[::-1]:
            return s + s[:i][::-1]

while True:
    try:
        s = input().strip()
        print(make_palindrome(s))
    except EOFError:
        break