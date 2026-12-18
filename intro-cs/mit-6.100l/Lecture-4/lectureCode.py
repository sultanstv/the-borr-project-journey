'''
# find a sum of even numbers

evenNums = 0
for i in range(5,6):
    if i%2==0:
        evenNums+=1

print(evenNums)


###########################################################################################

# search for sliced strings

s = "demo loops - fruit loops"

for i in s:
    if i in 'iu':
        print("There is an i or u.")
        break

###########################################################################################

# some shit from lecture

an_letters = "aefhilmnorsxAEDHILMNORSX"

word = input("I will cheer for you! Enter a word: ")
times = int(input("Enthusiasmprime = False
primeSum = 0

for i in range(3, 1000,2):
    prime=True
    for j in range(2,i):
        if i%j==0:
            prime = False
    if prime:
        primeSum+=i

print(primeSum)
 level (1-10): "))

for c in word:
    if c in an_letters:
        print(f"Give me an {c}: {c}")
    else:
        print(f"Give me a {c}: {c}")
print("What's that spell?")
for i in range(times):
    print(word, "!!!")


############################################################################################

# seen string search

s = "abca"
seen = ""
for char in s:
    if char not in seen:
        seen+=char
print(len(seen))

############################################################################################


guess = 0
x = int(input("Enter an integer: "))
while guess**2 < x:
    guess+=1
if guess**2 == x:
    print(f"Square root of {x} is {guess}.")
else:
    print(f"{x} is not a perfect square.")

############################################################################################

secretNum = 15
found = False
for i in range(1,11):
    if i==secretNum:
        print(f"Your secret number is {i}")
        found = True
if not found:
    print("Secret number is not found.")
 
############################################################################################
 

cube = int(input("Enter an integer: "))
for guess in range(abs(cube)+1):
    if guess**3>= abs(cube):
        break
if guess**3 != abs(cube):
    print(cube, "is not a perfect cube.")
else:
    if cube < 0:
        guess = -guess
    print(f"Cube root of {cube} is {guess}")

#############################################################################################


for alyssa in range(11):
    for ben in range(11):
        for cindy in range(11):
            total = (alyssa+ben+cindy == 10)
            two_less = (ben == alyssa-2)
            twice = (cindy == 2*alyssa)
            if total and two_less and twice:
                print(f"Alyssa sold {alyssa} tickets.")
                print(f"Ben sold {ben} tickets")
                print(f"Cindy sold {cindy} tickets")

#############################################################################################


num = 1507
result = ''
if num == 0:
    result = 0
while num > 0:
    result = str(num%2) + result
    num = num//2

print(result)

#############################################################################################


n = int(input("Enter positive integer: "))
for i in range(abs(n)+1):
    if i**3 >= abs(n):
        break
if i**3 != abs(n):
    print(f"{n} is not perfect cube!")
else:
    if n < 0:
        i = -i
    print(f"Cube root of {n} is {i}")

#############################################################################################

x = int(input("Enter an integer: "))
ans = 0
while ans**3 < abs(x):
    ans+=1
if ans**3 != abs(x):
    print(x, "is not a perfect cube")
else:
    if x < 0:
        ans = -ans
    print(f"Cube root of {x} is {ans} ")

#############################################################################################

maxVal = int(input('Enter a positive integer: '))
i = 0
while i < maxVal:
    i += 1
print(i)



#############################################################################################


x = int(input("Enter an integer greater than 2: "))

smallestDivisor = None
largestDivisor = None

if x%2==0:
    smallestDivisor = 2
    largestDivisor = x // 2
else:
    for guess in range(3, x, 2):
        if x % guess == 0: 
            smallestDivisor = guess
            largestDivisor = x // guess
            break

print("------------------------------------")

if smallestDivisor != None:
    print(f"Smallest divisor of {x} is {smallestDivisor}.")
    print(f"Largest divisor of {x} is {int(largestDivisor)}")
else:
    print(f"{x} is prime number.")



##############################################################################################

x = int(input("Enter a number: "))  # for example 8. root is 2, power is 3
found = False
# prints 2 integers, root and pwr such that 1<pwr<6 and root**pwr is equal to integer entered (x)

# prints root and power of x,  1 < pwr < 6
for root in range(x): 
    for pwr in range(2,6):
        if root**pwr == x:
            print(f"the root of {x} is {root} and power is {pwr}")
            found = True

if found != True:
    print("No such pair exist")



#############################################################################################


prime = False 
primeSum = 0

for i in range(3, 1000,2):
    prime=True
    for j in range(2,i):
        if i%j==0:
            prime = False
            break
    if prime:
        primeSum+=i

print(primeSum)


#############################################################################################










###################################################
# exaustive enumeration for aproximate square root
###################################################

x = float(input("Enter a number: "))
epsilon = 0.01
step = epsilon**2
num_guesses = 0
ans=0.0

while abs(ans**2-x) >= epsilon and ans*ans <= x:
    ans += step
    num_guesses += 1
print(f"number of guesses={num_guesses}")
if abs(ans**2-x) >= epsilon:
    print("Failed on square root of {x}")
else:
    print(f"{ans} is close to square root of {x}.")









###################################################
# Using bisection search to aproximate sq. root
###################################################

x = float(input("Enter a number: "))
negative = False
epsilon = 0.01
numGuesses = 0
low = 0
high = max(1,x)
ans = (high+low)/2

while abs(ans**2-x) >= epsilon:
   # print(f"low={low}, high={high}, ans={ans}")
    numGuesses+=1
    if ans**2 < x:
        low=ans
    else:
        high=ans
    ans = (high+low)/2



print(f"Number of guesses={numGuesses}")
print(f"{ans} is close to square root of {x}")







###################################################
# Using bisection search to aproximate cube root
###################################################

x = float(input("Enter a number: "))

epsilon = 0.01
numGuesses = 0
low = 0
high = max(1,x)
ans = (high+low)/2
if x<0:
    low=x

while abs(ans**3-x) >= epsilon:
   # print(f"low={low}, high={high}, ans={ans}")
    numGuesses+=1
    if ans**3 < x:
        low=ans
    else:
        high=ans
    ans = (high+low)/2

print(f"Number of guesses={numGuesses}")
print(f"{ans} is close to cube root of {x}")







###################################################
# bisection search to estimate log base 2
###################################################

x = int(input("Enter a number: "))
epsilon = 0.01
#find the lower bound on ans
lowerBound = 0
while 2**lowerBound < x:
    lowerBound+=1
low = lowerBound-1
high = lowerBound+1

#Perform bisection search
ans = (high+low)/2
while abs(2**ans - x) >= epsilon:
    if 2**ans < x:
        low = ans
    else:
        high = ans
    ans = (high + low)/2
print(f"{ans} is close to the log base 2 of {x}")

'''



##############################
#####  Egg drop problem  #####
##############################

high = 102 #highest floor
low = 1
mid = int((high+low)/2)
eggs = 7
broken = True 

while broken==True and eggs > 0:
    print(f"You drop egg from {high} floor")
    prompt = input("Does it broke? 'yes' or 'no': ")
    if prompt == 'yes':
        high = int(mid)
        mid = (high+low)/2
        eggs-=1
        broken=True
    if prompt=="no":
        print(f"Egg not broken on {high} floor")
        broken = False
    if eggs ==0:
        print("You are out of eggs!")
