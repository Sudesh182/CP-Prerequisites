import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

while True:
    try:
        n = int(input())
        rev = int(str(n)[::-1])  # reverse number

        if not is_prime(n):
            print(f"{n} is not prime.")
        elif n != rev and is_prime(rev):
            print(f"{n} is emirp.")
        else:
            print(f"{n} is prime.")

    except EOFError:
        break