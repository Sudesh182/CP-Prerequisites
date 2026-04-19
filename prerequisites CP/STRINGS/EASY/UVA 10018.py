def is_palindrome(n):
    return str(n) == str(n)[::-1]

t = int(input())

for _ in range(t):
    n = int(input())
    count = 0

    while True:
        rev = int(str(n)[::-1])
        n = n + rev
        count += 1

        if is_palindrome(n):
            print(count, n)
            break