n = int (input("divizorii lui 3 pana la "))
if n < 0:
    n = -n
    for x in range (1, n + 1):
        if x % 3 == 0 and x % 5 != 0:
            print (-x)
else:
    for x in range (1, n + 1):
        if x % 3 == 0 and x % 5 != 0:
            print (x)