n = int(input("introduceti nr: "))
nr_nou = 0
p = 1
while n != 0:
    c = n % 10
    if c % 2 == 1:
        nr_nou = nr_nou + c * p
        p = p * 10
    n = n // 10
print (nr_nou)