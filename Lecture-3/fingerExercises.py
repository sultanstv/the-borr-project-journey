'''

N = int(input("Enter a positive integer please: "))
for i in range(N):
    print("Hello world!")


#-------------------------------------------------------------------------


x = int(input("Enter any number: "))
ans = 0
for numIterations in range(abs(x)):
    ans += abs(x)
print(f"{x}*{x}={ans} ")



#--------------------------------------------------------------------------




x=3
for j in range(x):
    print('Iteration of outer loop')
    for i in range(x):
        print("     Iteration of inner loop")


#---------------------------------------------------------------------------

'''

primeNumSum = 0

for i in range(3, 1000):
    isPrime = True
    for j in range(2, i):
        if i % j == 0:
            isPrime = False
            break
    if isPrime:
        primeNumSum += i

print(f"Sum of prime numbers is: {primeNumSum}")



