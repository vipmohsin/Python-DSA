# Q29: Trapping Rain Water
# Problem: Given an array representing elevation heights, calculate how much rainwater can be trapped between the bars.


# Input
# height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]


# Expected output
# Trapped water: 6

height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]

left = 0
right = len(height) -1

maxLeft =0
maxRight =0



trapped_water = 0
while left < right:
    water =0
    if height[left] > maxLeft:
        maxLeft= height[left]
        
    if height[right] > maxRight:
        maxRight = height[right]    
    
    
    if maxLeft <= maxRight:
        water = maxLeft -height[left]
        left +=1
    else:
        water = maxRight -height[right]
        right -=1
    
    if water > 0:
        trapped_water += water
    
    
print(f"Trapped water: {trapped_water}")



# Complexity
# - Time: O(n) — each pointer moves inward.
# - Auxiliary space: O(1) — only a fixed number of variables.



# EXPLANATION:

# 1. HOW IS WATER TRAPPED?

# Water can be stored above a bar only when there are taller
# bars that can hold it from both the left and right sides.

# The amount of water at any position depends on:

#     Water = min(MaxLeft, MaxRight) - CurrentHeight

# Where:

# - MaxLeft: tallest bar encountered on the left side.
# - MaxRight: tallest bar encountered on the right side.
# - CurrentHeight: height of the bar at the current position.

# We use the smaller of MaxLeft and MaxRight because water
# cannot rise above the shorter boundary.

# If the calculated water is negative, we treat it as zero.


# 2. WHY DO WE USE TWO POINTERS?

# Instead of checking every position with nested loops,
# we use two pointers:

# - left starts at index 0.
# - right starts at the last index.
# - maxLeft tracks the tallest bar seen from the left.
# - maxRight tracks the tallest bar seen from the right.

# Both pointers move towards the center.

# This allows us to process the array in one traversal.


# 3. HOW DO WE DECIDE WHICH POINTER TO MOVE?

# We compare maxLeft and maxRight.

# CASE A: maxLeft <= maxRight

# The left boundary is the smaller boundary.

# Therefore, the left side determines the maximum water
# that can be stored at the current left position.

# We calculate:

#     water = maxLeft - height[left]

# Then move the left pointer forward.

# CASE B: maxLeft > maxRight

# The right boundary is the smaller boundary.

# Therefore, the right side determines the maximum water
# that can be stored at the current right position.

# We calculate:

#     water = maxRight - height[right]

# Then move the right pointer backward.


# 4. WHY IS THIS APPROACH CORRECT?

# The smaller maximum boundary limits the water level.

# For example:

#     maxLeft = 4
#     maxRight = 7
#     current height = 1

# The smaller boundary is 4.

# Therefore:

#     water = 4 - 1
#           = 3 units

# We can safely calculate the water on the left because
# the right boundary is already at least as tall as the
# left maximum.

# The same reasoning applies to the right side when
# maxRight is smaller.


# 5. HOW IS THE TOTAL WATER CALCULATED?

# For every processed position:

# - Calculate the trapped water.
# - If the result is positive, add it to trapped_water.
# - Move the corresponding pointer.
# - Continue until the pointers meet.


# 6. TIME AND SPACE COMPLEXITY

# TIME COMPLEXITY: O(n)

# Each pointer moves towards the center.
# Every position is processed at most once.

# SPACE COMPLEXITY: O(1)

# We use only a fixed number of variables:
# left, right, maxLeft, maxRight, water,
# and trapped_water.

# We do not create any additional arrays.
# """