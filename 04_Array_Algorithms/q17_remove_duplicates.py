"""
Q17: Create a list of unique elements while preserving their original order.

Problem:
Create a list of unique elements while preserving their original order.

Sample input:
1 2 2 3 1

Expected output:
1 2 3

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n=[1,1,2,2,3,1]
result = []

for num in n:
   if num not in result:
       result.append(num)
    
print(result)

# Time	O(n²) worst case
# Space	O(n)



# second approach -----------

result = []
seen = set()

for num in n:
    if num not in seen:
        result.append(num)
        seen.add(num)

print(result)        


# Time	O(n) average
# Space	O(n)