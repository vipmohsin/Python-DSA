# Q35 — Count Occurrences of Anagrams
# New problem
#  Sliding Window + Frequency Counting

# Problem
# Given a string text and a pattern pattern, count how many times an anagram of the pattern appears as a contiguous substring in the text.

# An anagram contains exactly the same characters with the same frequencies, but the order can be different.
# Input
# text = "forxxorfxdofr"
# pattern = "for"


# Expected output
# Count: 3


# The matching substrings are:
# "for"
# "orf"
# "ofr"


text = "forxxorfxdofr"
pattern = "for"

count =0
pattern_count = {}

# we create the dictionary of pattern so we can compare with
for s in pattern:
    pattern_count[s] = pattern_count.get(s, 0) + 1
    
# here we create a window of patterns size to compare with the pattern
window_freq={}
for i in range(len(pattern)):   
    window_freq[text[i]] = window_freq.get(text[i],0) +1     

# here we check if the pattern_dict and wind_dict are same then we increase teh count
if pattern_count == window_freq:
    count +=1
    
# we start the loop from 1 because we already created the first window. we end the loop at text_len - pattern_len because the window already calculates next n-1 values 
for i in range(1,len(text)- len(pattern)+1 ):
    # we create two variables so we dont have to calculate the position of outgoing and incoming element each time
    incoming = text[i + len(pattern) - 1]
    outgoing = text[i - 1]
        
    # we check if the letter that is coming in the window already exists in it   
    window_freq[incoming] = window_freq.get(incoming,0) +1
    
    # we decrease the count of letter that is going out of the window
    window_freq[outgoing] -=1
    
    # if in the wind_freq the outgoing letter's count reaches 0 we remove it 
    if window_freq[outgoing] <= 0:
         window_freq.pop(outgoing)

    # here wecheck again for every window if they are same
    if pattern_count == window_freq:
        count +=1
    
    # Each Window 
    print(window_freq)
    
print(f"Count: {count}")



# Complexity Analysis
# Time:	O(n × k)
# Auxiliary space:  O(k)
# The dictionary comparison is responsible for the extra O(k) factor.



# first working solution

# for s in pattern:
#     if s in pattern_count:
#         pattern_count[s] += 1
#     else:
#         pattern_count[s] = 1
    
# window_freq={}
# for i in range(len(pattern)):
#     if text[i] in window_freq:
#         window_freq[text[i]] += 1
#     else:
#         window_freq[text[i]] = 1
         

# print(pattern_count,window_freq)
# if pattern_count == window_freq:
#     count +=1
# for i in range(1,len(text)- len(pattern)+1 ):
    
        
        
#     if text[i + len(pattern) -1 ] in window_freq:
#         window_freq[text[i+ len(pattern) -1]] +=1
        
#     else:
#         window_freq[incoming] = 1
        
#     window_freq[outgoing] -=1
#     if window_freq[outgoing] <= 0:
#          window_freq.pop(outgoing,None)

#     if pattern_count == window_freq:
#         count +=1
    
#     print("i:", i)
#     print("Outgoing:", outgoing)
#     print("Incoming:", text[i + len(pattern)-1])
#     print(window_freq)
    
# print(count)