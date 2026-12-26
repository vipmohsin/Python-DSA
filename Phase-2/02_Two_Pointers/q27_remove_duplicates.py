# Q27 — Remove Duplicates from Sorted Array
# Problem: Given a sorted list, remove duplicate elements in-place while maintaining the original order.

# Input:

# n = [1, 1, 2, 2, 3, 4, 4, 5]
# Expected: [1, 2, 3, 4, 5]

# n = [1, 1, 1, 2, 2, 3]
# Expected: [1,2,3]

# n = [1, 1, 1, 1]
# Expected: [1]

# n = [1, 2, 3, 4]
# Expected: [1, 2, 3, 4]

# n = [1]
# Expected: [1]

# n = []
# Expected: []



n = [1, 1, 2, 2, 3, 4, 4, 5]
slow = 0
fast = 1

while fast < len(n):
    if n[slow] != n[fast]:
        slow +=1
        n[slow] =n[fast]
    
    fast +=1

print(n)
print(n[:slow+1])


# Complexity analysis
# Time Complexity	O(n)	Fast pointer visits every element once.
# Auxiliary space complexity	O(1)	Modifies the original list without another data structure.