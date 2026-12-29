# Q30: Maximum Sum Subarray of Size K
# New topic: Sliding Window
# Problem: Given an array of integers and a number k, find the maximum sum of any contiguous subarray of size k.

# Input:
# n = [2, 1, 5, 1, 3, 2]
# k = 3


# Expected output:
# Maximum sum: 9


n = [2, 1, 5, 1, 3, 2]
k = 3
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
        
    print(maximum_sum)   
else:
    print(f"A subarray of size {k} cannot exist in an array of size {len(n)}.")
    
# Complexity analysis
# Time	O(n)
# Auxiliary space	O(1)


# My approach before nowing sliding window 

# for i in range(len(n) -k +1):
#     current_sum = 0
    
#     for j in range(i, k+i):
#         current_sum += n[j]
    
#     if current_sum > maximum_sum:
#         maximum_sum = current_sum

# print(maximum_sum)