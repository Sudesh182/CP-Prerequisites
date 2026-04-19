n = int(input())

for _ in range(n):
    s = input().strip()

    if s == "1" or s == "4" or s == "78":
        print("+")
    elif s.endswith("35"):
        print("-")
    elif s.startswith("9") and s.endswith("4"):
        print("*")
    elif s.startswith("190"):
        print("?")