n = int(input("nr randuri de *: "))
if n > 0:
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))

else:
    n = -n
    for i in range(1, n + 1):
        print(" " * (i - 1) + "*" * (2 * (n - i + 1) - 1))
print()