"""
Q20: Check whether a word reads the same forward and backward. Do not use slicing [::-1].

Problem:
Check whether a word reads the same forward and backward. Do not use slicing [::-1].

Sample input:
madam

Expected output:
True

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here
given = "python"
left =0
right=len(given)-1

while left < right:
    if given[left] == given[right]:
        left +=1
        right -=1
    else:
        print("Not palindrome")
        break
else:
    print("Palindrome")
    
sum