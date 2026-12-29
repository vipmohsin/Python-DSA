# Q33 — Minimum Average Subarray of Size K
# Sliding Window
#  New problem

# Problem
# Given an array of integers and a number k, find the minimum average of any contiguous subarray of size k.
# Input
# n = [1, 12, -5, -6, 50, 3]
# k = 4


# Expected output
# Minimum Average: 0.5

n = [1, 12, -5, -6, 50, 3]
k = 4
n = [-5, -2, -8, -1, -9]
k = 2

if 0 < k <= len(n):
    
    current_sum = 0

    for i in range(k):
        current_sum += n[i]

    minimum_sum = current_sum

    for i in range(len(n) - k):
        
        current_sum -= n[i]
        current_sum += n[i+k]
        
        if current_sum < minimum_sum:
            minimum_sum = current_sum
            
    print(f"Minimum Average: {minimum_sum/k}")
else:
    print(f"A subarray of size {k} cannot exist in an array of size {len(n)}.")

# Complexity Analysis:
# Time: O(n)
# Space: O(1)