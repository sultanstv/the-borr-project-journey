'''

def isEven(i):
    return i%2==0

print(isEven(3))


for i in range(1,10):
    if isEven(i):
        print(f"{i} is even")
    else:
        print(f"{i} is odd")



def divBy(n,d):
    while n > 0 and d >0:
        return n%d==0
        

print(divBy(10,3))
print('-----------------------------')
print(divBy(195,13))





def eval_quadratic(a, b, c, x):
    """
    a, b, c: numerical values for the coefficients of a quadratic equation
    x: numerical value at which to evaluate the quadratic.
    Returns the value of the quadratic a×x² + b×x + c.
    """
    # Your code here
    return a*x**2+b*x+c




# Examples:
print(eval_quadratic(1, 1, 1, 1)) # prints 3

'''


def two_quadratics(a1, b1, c1, x1, a2, b2, c2, x2):
    """
    a1, b1, c1: one set of coefficients of a quadratic equation
    a2, b2, c2: another set of coefficients of a quadratic equation
    x1, x2: values at which to evaluate the quadratics
    Evaluates one quadratic with coefficients a1, b1, c1, at x1.
    Evaluates another quadratic with coefficients a2, b2, c2, at x2.
    Prints the sum of the two evaluations. Does not return anything.
    """
    # Your code here
    return (a1*x1**2+b1*x1+c1)+(a2*x2**2+b2*x2+c2)



# Examples:
two_quadratics(1, 1, 1, 1, 1, 1, 1, 1) # prints 6
print(two_quadratics(1, 1, 1, 1, 1, 1, 1, 1)) # prints 6 then None
