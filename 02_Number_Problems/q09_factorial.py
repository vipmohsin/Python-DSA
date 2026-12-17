"""
Q09: Calculate the factorial of a non-negative integer. Do not use math.factorial().

Problem:
Calculate the factorial of a non-negative integer. Do not use math.factorial().

Sample input:
5

Expected output:
120

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n= int(input("Enter a Number: "))
if(n < 0):
    print("Factorial is not defined for negative integers")

else:
    factorial = 1

    for i in range(1,n+1):
        factorial*=i
        
    print(f"factorial of {n} is : {factorial}")