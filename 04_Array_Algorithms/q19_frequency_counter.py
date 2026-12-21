"""
Q19: Count how many times each element appears in a list.

Problem:
Count how many times each element appears in a list.

Sample input:
1 2 2 3 1 2

Expected output:
1: 2, 2: 3, 3: 1

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n=[1,2,2,3,1,2]
result ={}

for num in n:
    if num in result:
        result[num] +=1
    else:
        result[num] =1
        
print(result)