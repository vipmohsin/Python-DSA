"""
Q11: Find the largest element in a list without using max().

Problem:
Find the largest element in a list without using max().

Sample input:
4 8 2 15 6

Expected output:
15

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n=(4,8,2,15,6,90)
largest = n[0]

for i in range(1,len(n)):
    if n[i] > largest:
        largest = n[i]
        
print(f"Max Num: {largest}")