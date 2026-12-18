# Problem 1 - Bisection Search Practise
# Write a program using bisection search to find the forth root of a number inputted by the 
# user. Print the forth root calculated with max error of 0.01. 

# x = float(input("Using bisection search calculate the forth root of: " )) #16
# epsilon = 0.01
# low = 0 
# high = max(1,x) # 16
# ans = (low+high)/2 # 8

# while abs(ans**4-x) >= epsilon:
#     if ans**4>x:
#         high = ans
#     else:
#         low = ans
#     ans = (low+high)/2

# print(f"The forth root of {x} is {ans}")




# Problem 2 - Functions 
# Write a Python function to check whether a number falls in a given range.

# def givenRange(x,a,b):
#     if a<=x<=b:
#         return "yes"
#     else:
#         return "no"

# print(givenRange(1,5,10))
# print(givenRange(5,1,10))




# Problem 3 - Functions 
# Write a Python function to check whether a number is perfect or not.
# (In number theory, a perfect number is a positive integer that is equal 
# to the sum of its proper positive divisors, excluding the number itself).
# 6 = 1+2+3 so perfect. to check we need add it divisors and get the number x.

def perfectNum(x):
    while x%2==0:
        sum = 0
        for i in range(1,x): #1,2,3,4,5,6 if 6%1==0 - 6%2
            if x%i==0:
                sum+=i
        if sum == x:
            return True
        else:
            return False

print(perfectNum(6))

# Problem 4 - Approximation Algorithm (see Lecture 5 slides for similar problem)
# Write an approximation algorithm to calculate the forth root of some 
# number inputted by the user. 
# Print the result and the number of iterations required to reach that result. 
# The program should not accept negative numbers. Initial parameters epsilon 
# (i.e. accuracy), initial guess, increment and num_guesses are defined below.

# example initial parameters
# epsilon = 0.01
# ans = 0.0
# increment = 0.001
# num_guesses = 0



