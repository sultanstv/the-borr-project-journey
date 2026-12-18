# Lecture 3 code
'''

count = 2
where = input("You are in the Lost Forest. Go left or right? ")
while where == "right" and count > 0:
    where = input("You are in the Lost Forest. Go left or right? ")
    count -= 1  
    print(":(")
    break
print("You got out of the Lost forest! ")


x = int(input("Enter a number to count it factorial: "))
i = 1  #loop variable
factorial = 1
while i <= x:
    factorial *= i
    i += 1
print(f"{x} factorial is {factorial}.")

'''

x = int(input())
factorial = 1
for i in range(1, x+1, 1):
    factorial *= 1
print(f"{x} factorial is {factorial}.")
