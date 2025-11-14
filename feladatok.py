import random

def forosszege():
    n = random.randint(10, 20)
    print(f"Az n értéke: {n}")
    osszeg = 0
    for i in range(1, n + 1):
        osszeg += i
    return osszeg

def whileosszefe():
    n = random.randint(10, 20)
    print(f"Az n értéke: {n}")
    osszeg = 0
    i = 1
    while i <= n:
        osszeg += i
        i += 1
    return osszeg