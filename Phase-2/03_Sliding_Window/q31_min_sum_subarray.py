# Q31 — Minimum Sum Subarray of Size K
# New problem
# Problem
# Given an array of integers and a number k, find the minimum sum of any contiguous subarray of size k.

# Input:
# n = [2, 1, 5, 1, 3, 2]
# k = 3


# Expected output:
# Minimum sum: 6


n = [2, 1, 5, 1, 3, 2]
k = 6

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
            
    print(f"Minimum Sum: {minimum_sum}")
else:
    print(f"A subarray of size {k} cannot exist in an array of size {len(n)}.")

# Complexity Analysis:
# Time: O(n)
# Space: O(1)