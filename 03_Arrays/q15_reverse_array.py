"""
Q15: Reverse a list without using reverse() or slicing [::-1].

Problem:
Reverse a list without using reverse() or slicing [::-1].

Sample input:
1 2 3 4

Expected output:
4 3 2 1

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here
n = [1,2,3,7,6,5,4]

left =0
right =len(n)-1

while left < right:
    n[left] , n[right] = n[right] , n[left]
    left +=1
    right -=1
    
print(n)

# two pointer approach 