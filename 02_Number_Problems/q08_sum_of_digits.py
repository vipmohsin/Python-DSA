"""
Q08: Calculate the sum of the digits of an integer.

Problem:
Calculate the sum of the digits of an integer.

Sample input:
1234

Expected output:
10

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n=-1234
n= abs(n)
result = 0

while(n>0):
    result += n % 10
    n= n//10


print(f"Sum of digits: {result}")

# - Time complexity: O(d)
# - Space complexity: O(1)

# Here, d represents the number of digits.