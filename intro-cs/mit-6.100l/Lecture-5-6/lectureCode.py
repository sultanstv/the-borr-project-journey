'''
# bisection search square root

x = 0.5
epsilon = 0.01
num_guesses = 0
low = 0
high = max(1,x)
guess = (high+low)/2

while abs(guess**2-x) >= epsilon:
    if guess**2 < x:
        low=guess
    else:
        high=guess
    guess = (high+low)/2.0
    num_guesses+=1


print(f"Number of guesses = {num_guesses}")
print(f"{guess} is close to square root of {x}")



############################################################

# cube root bisection search

cube = 27
epsilon = 0.01
low = 0
high = max(1,cube)
guess = (high+low)/2
numGuesses = 0

if cube<0:
    low = cube

while abs(guess**3-cube) >= epsilon:
    if guess**3 < cube:
        low=guess
    else:
        high=guess
    guess = (high+low)/2
    numGuesses+=1

print(f"{guess} is close to cube root of {cube}")
print(f"{numGuesses} guesses")       

############################################################
'''

############################################################
  



