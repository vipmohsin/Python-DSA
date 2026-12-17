"""
Q10: Determine whether an integer is a prime number.

Problem:
Determine whether an integer is a prime number.

Sample input:
7

Expected output:
Prime

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n= int(input("Enter a number: "))

if n < 2:
    print("Not Prime")
else:    
    prime= True
    print(f"Square Root of {n} is {int(n ** 0.5) + 1}")
    for i in range(2, int(n ** 0.5) + 1):
        if n%i == 0:
            prime = False
            break

    if prime:
        print("Prime")
    else:
        print("Not Prime")