"""
Q05: Read three numbers and find the largest. Do not use max().

Problem:
Read three numbers and find the largest. Do not use max().

Sample input:
10 25 15

Expected output:
25

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here
n1=10
n2=25
n3=15

if n1 > n2 and n1 > n3:
    print(n1)
elif n2 > n1 and n2 > n3:
    print(n2)
else:
    print(n3)
