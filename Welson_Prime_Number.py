def factorial(x):
    fac = 1
    for i in range(1, x+1):
        fac *= i
    return fac


## Welson function recive a postive number and return all primes below it #######


def Welson(x):
    for m in range(2, x):
        if factorial(m-1) % m == m-1:
            print(m)
Welson(9)
