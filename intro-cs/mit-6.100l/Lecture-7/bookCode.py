# Function for finding roots

# def findRoot(x, power, epsilon):
#     if x<0 and power%2==0:
#         return None
#     low = min(-1, x)
#     high = max(1,x)

#     ans = (high+low)/2
#     while abs(ans**power-x) >= epsilon:
#         if ans**power < x:
#             low=ans
#         else:
#             high=ans
#         ans = (high+low)/2
#     return ans

# print(findRoot(8, 3, 0.001))




# ''' Write a function is_in that accepts two strings as
#  argument and returns True if either string occurs anywhere in the
#  other, and False otherwise. Hint: you might want to use the built-in
#  str operator in.
# '''

# def isIn(x, y):
#     if x in y or y in x: # or we can  return x in y or y in x without if/else
#         return True
#     else:
#         return False
      



# '''
# Write a function to test is_in.
# '''

# def testIsIn(): 
#     assert isIn("hello", "ell") == True
#     assert isIn("cat", "concatenate") == True
#     assert isIn("python", "java") == False
#     assert isIn("hello", "hello") == True
#     assert isIn("", "hello") == True
#     assert isIn("", "") == True
    
#     print("All test passed")

# testIsIn()



def mult(x, y=1):
    return x*y

print(mult(5))
print(mult(5,5))
