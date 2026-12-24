# Q25 — Pair Sum (Two Pointers) 
# Given a sorted list, determine whether two numbers add up to a target.

# Input:
#   n = [1, 2, 4, 6, 8, 9]
#   target = 10

# Expected output:  
#   Pair found: 2, 8

n = [1, 2, 4, 6, 8, 9]
target = 10

# test cases
# n = [1, 2, 3, 4, 5]
# target = 20  

# n = [1, 2, 3, 4, 5]
# target = 6  

print(n)
print(f"target: {target}")

left =0
right = len(n) -1

while left < right:
    if n[left] + n[right] == target:
        print(f"Pair found: {n[left] }, {n[right]}")
        break
    
    if n[left] + n[right] < target:
        left +=1
    else:
        right -=1    
else:
    print("No pair found")        
    
    
# Complexity Analysis:
# Time Complexity: O(n)
# Auxilary space complexity: O(1)