# Q37 — Longest Consecutive Sequence
# Problem:

# Given an unsorted list of integers, find the length of the longest sequence of consecutive numbers.

# The numbers do not need to be next to each other in the original list.

# Input:
# # n = [100, 4, 200, 1, 3, 2]

# Expected output:
# Longest consecutive length: 4


# Explanation:

# The longest consecutive sequence is:
# [1, 2, 3, 4]

# Tests:
# [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]  # 9
# [1, 2, 0, 1]                    # 3
# [10]                            # 1
# []                              # 0
# [5, 5, 5, 5]                    # 1


n =[5, 5, 5, 5]    
numbers= set(n)
longest = 0

for num in numbers:
    count=1
    # Here we check if the num is starting of a sequence or not because if num-1 exists then it cant be the start of the sequence
    if num -1 not in numbers:
        k=1
        print(f"Starting Number:{num}")
        # we check the sequence by doing num + (k) that increases after every iteration and also the counter along with it
        while num +k  in numbers:
            count+=1
            k+=1
    # we choose the maximum of both values for each element  
    longest = max(count,longest)

print(longest)


# Complexity analysis
# - Time: O(n) average.
# - Space: O(n) for the set.