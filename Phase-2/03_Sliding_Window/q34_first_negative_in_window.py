# Q34 — First Negative Number in Every Window of Size K
# New problem
#  Sliding Window

# Problem
# Given an array of integers and a number k, find the first negative number in every contiguous subarray (window) of size k.

# If a window contains no negative number, output 0.
# Input
# n = [12, -1, -7, 8, -15, 30, 16, 28]
# k = 3


# Expected output
# [-1, -1, -7, -15, -15, 0]


from collections import deque

n = [12, -1, -7, 8, -15, 30, 16, 28]
k = 3

queue = deque()
result = []

for i in range(len(n)):

    # Add negative number's index
    if n[i] < 0:
        queue.append(i)

    # Remove negative numbers outside the window
    if queue and queue[0] <= i - k:
        queue.popleft()

    # Process each complete window
    if i >= k - 1:
        if queue:
            result.append(n[queue[0]])
        else:
            result.append(0)

print(result)


# Complexity analysis
# - Time: O(n) — each index enters and leaves the queue at most once.
# - Space: O(k) — the queue can hold up to k negative indices.

