"""
Q18: Find the target in a list. Return its index (zero-based), or -1 if absent.

Problem:
Find the target in a list. Return its index (zero-based), or -1 if absent.

Sample input:
List: 4 7 2 9; Target: 2

Expected output:
2

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n = [4,7,2,9]
target = 2

index =-1

for i in range(len(n)):
    if n[i] == target:
        index = i
        break

print(index)

# - Best case: O(1) — target is at the first position.
# - Worst case: O(n) — target is at the end or absent.
# - Space: O(1) — no additional data structure.