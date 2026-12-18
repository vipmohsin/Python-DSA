"""
Q14: Count the even and odd numbers in a list.

Problem:
Count the even and odd numbers in a list.

Sample input:
1 2 3 4 5

Expected output:
Even: 2, Odd: 3

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n = (1,2,3,4,5)
even,odd = 0 ,0

for i in range(len(n)):
    if n[i] % 2 == 0:
        even+=1
    else:
        odd+=1

print(f"Even: {even}, Odd: {odd}")