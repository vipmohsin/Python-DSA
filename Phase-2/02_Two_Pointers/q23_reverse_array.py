# Q23 — Reverse an array using Two Pointers.

# Input:[10, 20, 30, 40, 50]

n = [10, 20, 30, 40, 50]
print(n)
left = 0
right = len(n) - 1

while left < right:
    n[left], n[right] = n[right], n[left]

    left += 1
    right -= 1

print(n)


# Complexity analysis
# - Time Complexity: O(n) — approximately half the elements are swapped.
# - Auxiliary Space: O(1) — we modify the original list without creating another list.