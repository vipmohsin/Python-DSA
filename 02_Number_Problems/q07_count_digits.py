"""
Q07: Count the number of digits in an integer.

Problem:
Count the number of digits in an integer.

Sample input:
58392

Expected output:
5

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n= -58392

# check if the number is negative make it positive
n = abs(n) if n < 0 else n
count=0

if n == 0:
    count=1

while(n > 0):
    n= n//10
    count+=1

print(count)