# Q36 — Longest Substring Without Repeating Characters
# New problem
#  Sliding Window + Hash Set

# Problem
# Given a string, find the length of the longest contiguous substring that contains no repeating characters.
# Input
# text = "abcabcbb"

# Expected output
# Longest length: 3

# Explanation:
# The longest substring without repeating characters is "abc".

text = "abcdef"
if len(text) > 0:   
    left = 0
    seen ={text[left]}
    longest=len(seen)

    for right in range(1,len(text)):
        # we keep removing the charachters until the duplicate cahracter is removed
        while text[right] in seen:
            seen.remove(text[left])
            left+=1
            
        # we add the character after removing it from the window if it was in there
        seen.add(text[right])
        
        # we update the counter for every window
        longest = max(longest, len(seen))

    print(longest)
else:
    print(0)
    

# Complexity
# - Time: O(n) — each character enters and leaves the set at most once.
# - Space: O(k) — where k is the number of distinct characters in the current window.