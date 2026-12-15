n = int(input("n = "))
if n < 0:
    n = -n
for x in range (-n, n + 1):
    y = x*x - 2 * x + 1
    print (x, y)