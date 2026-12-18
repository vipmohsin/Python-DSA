"""
Q12: Find the smallest element in a list without using min().

Problem:
Find the smallest element in a list without using min().

Sample input:
4 8 2 15 6

Expected output:
2

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n = (4,8,2,15,6)
smallest = n[0]

for i in range(1,len(n)):
    if n[i] < smallest:
        smallest = n[i]

print(f"Min Num: {smallest}")