# Q26 — Move Zeros to the End (Two Pointers)
# Problem: Given a list of integers, move all zeros to the end while maintaining the relative order of the non-zero elements.

# Important: Modify the original list. Do not create a new list.

# Input
#    n = [0, 1, 0, 3, 12]

# Expected output
#   [1, 3, 12, 0, 0]

n = [0, 1, 0, 3, 12]

# test cases
# n = [0, 0, 1, 2, 3]
# n= [1, 2, 3, 0, 0]
# n=[0]
# n=[]
# n=[0,0,0]
print(n)


left = 0
right = 1

while right < len(n):
    if n[left] == 0:
        if n[right] !=0:
            n[left] , n[right] = n[right] , n[left]
            left +=1
            
    else:
        left +=1
    right +=1
        
print(n)

# Complexity analysis
# - Time: O(n) — one traversal.
# - Auxiliary space: O(1) — swaps happen in the original list.