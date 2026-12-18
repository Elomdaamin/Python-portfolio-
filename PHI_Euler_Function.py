def factorial(x):
    fac = 1
    for i in range(1, x+1):
        fac *= i
    return fac


## Euler Phi Function recive a postive number and return number of primes below it ###


def Euler(x):
    count=0
    for m in range(2, x):
        if factorial(m-1) % m == m-1:
            count+=1
    return(count) 
            
print(Euler(10)) 