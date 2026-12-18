"""
Q13: Calculate the sum of list elements without using sum().

Problem:
Calculate the sum of list elements without using sum().

Sample input:
1 2 3 4 5

Expected output:
15

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n = (1,2,3,4,5)
total = 0

for i in range(len(n)):
    total += n[i]
    
print(f"Total {total}")