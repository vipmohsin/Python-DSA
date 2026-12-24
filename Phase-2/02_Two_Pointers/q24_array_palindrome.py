# Q24 - Now use Two Pointers to check whether a list is a palindrome.

# Example: [1, 2, 3, 2, 1]
# Expected output: "Palindrome"

n = [10, 20, 30, 40, 50]
print(n)
left = 0
right = len(n) - 1

while left < right:
    if n[left] == n[right]:
        left += 1
        right -= 1
    else:
        print("Not Palindrome")
        break
else:
    print("Palindrome")
    


# Complexity
# - Time: O(n) — worst case, we compare approximately half the elements.
# - Auxiliary space: O(1) — only two pointers are used.