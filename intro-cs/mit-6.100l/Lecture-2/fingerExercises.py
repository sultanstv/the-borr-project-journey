'''

bDay=input("Enter your birthday in ''dd/mm/yyyy' format: ")
print(f"You were born in the year {bDay[6:]}")
print(f"You are {2026- int(bDay[6:])} years old")

#-------------------------------------------------------------------------

numX = int(input("How many times should I print the letter X? "))
toPrint = ''
count = 0
while count < numX:
    toPrint += "X"
    count+=1
print(toPrint)
'''
#-------------------------------------------------------------------------

num1=int(input("Enter 1st number: "))
num2=int(input("Enter 2nd number: "))
x = 1
while True:
    if x%num1 == 0 and x%num2 == 0:
        break
    x+=1
print(f"{x} is divisible by {num1} and {num2}")


#-------------------------------------------------------------------------
'''

number = 0
counter  = 9
while counter > 0:
    number += input("Enter integer: ")
    

'''



