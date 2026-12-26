# Q28 — Container With Most Water (Two Pointers)
# Problem: You are given a list of positive integers representing vertical lines. Find two lines that, together with the x-axis, form a container that holds the maximum amount of water.

# Input:
# height = [1, 8, 6, 2, 5, 4, 8, 3, 7] # Maximum water: 49
# height = [1, 1]                      # Maximum water: 1
# height = [4, 3, 2, 1, 4]             # Maximum water: 16
# height = [1, 2, 1]                   # Maximum water: 2


height = [1, 8, 6, 2, 5, 4, 8, 3, 7]


left =0
right = len(height) -1
maximum_water = 0

while left < right:
    
    h = min(height[left], height[right])
    
    if h * (right-left) > maximum_water:
        maximum_water = h * (right -left)
    
    if height[left] < height[right]:
        left+=1
    else:
        right-=1
    
    
print(f"Maximum Water: {maximum_water}")


# Complexity analysis
# - Time complexity: O(n) — each pointer moves inward at most n times.
# - Auxiliary space complexity: O(1) — no additional list or data structure.




### Explanation — Container With Most Water

# The formula for calculating the area is:

# **Area = Height × Width**

# In this problem, our goal is to find two vertical lines (pillars) that can hold the maximum amount of water.

# We use two pointers, `left` and `right`, starting from opposite ends of the list.

# First, we select the height of the shorter pillar using `min(height[left], height[right])`. We choose the shorter pillar because it limits the amount of water the container can hold. If we use the taller pillar's height, the water would overflow from the shorter side.

# Next, we calculate the width by finding the difference between the two pointer positions:

# **Width = right - left**

# After calculating the height and width, we multiply them to get the area.

# We then compare this area with the current `maximum_water` value. If the newly calculated area is greater, we update `maximum_water`.

# Finally, we move the pointer pointing to the shorter pillar:
# - If the left pillar is shorter, move `left` forward by 1.
# - If the right pillar is shorter or both pillars have equal heights, move `right` backward by 1.

# We repeat this process until both pointers meet.

# This approach allows us to find the maximum water container without checking every possible pair.