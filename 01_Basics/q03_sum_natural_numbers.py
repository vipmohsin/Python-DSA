"""
Q03: Read n and calculate the sum of all natural numbers from 1 to n.

Problem:
Read n and calculate the sum of all natural numbers from 1 to n.

Sample input:
5

Expected output:
15

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n=20
output=0
for i in range(1,n+1):
    output+=i

print(f"Output using loop: {output}")    

# Another way

output= n * (n+1) /2

print(f"Output by using formula: {output}")
