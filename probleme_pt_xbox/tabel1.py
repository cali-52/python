n = int(input("cate nr vor fii pe linie?"))
if n < 0:
    print ("nr trebuie sa fie natural")
for x in range (1, n + 1):
    for y in range (1, n + 1):
        print(x * y, end = " ")
    print()