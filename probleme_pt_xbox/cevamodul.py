n = int(input("modulul tau va fi:"))
for x in range (-n, n + 1):
    for y in range (-n, n + 1):
        if x != 0 and y != 0 and x + y == 0:
            print ("(", x, ",", y, ")")