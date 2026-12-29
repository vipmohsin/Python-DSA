# Q32 — Maximum Average Subarray of Size K
# New problem
#  Sliding Window

# Problem
# Given an array of integers and a number k, find the maximum average of any contiguous subarray of size k.
# Input
# n = [1, 12, -5, -6, 50, 3]
# k = 4


# Expected output
# Maximum Average: 12.75

n = [1, 12, -5, -6, 50, 3]
k = 4
if 0 < k <= len(n):
        
    current_sum =0

    for i in range(k):
        current_sum += n[i]


    maximum_sum= current_sum

    for i in range(len(n)-k):
        
        current_sum -= n[i]
        current_sum += n[i+k]
        
        if current_sum > maximum_sum:
            maximum_sum = current_sum
        
    print(f"Maximum Average: {maximum_sum/k}")   
else:
    print(f"A subarray of size {k} cannot exist in an array of size {len(n)}.")
    

# Complexity analysis
# - Time: O(n) — each element is processed a constant number of times.
# - Auxiliary Space: O(1) — only a few variables are used.