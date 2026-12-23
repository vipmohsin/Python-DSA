n = [1, 2, 3, 4]

#---- Task A – O(1)
# Return the first element of a list.
print("Tack A")
def get_first_element(n):
    return n[0]
first_element = get_first_element(n)
print(f"first_element: {first_element}")

# - Time complexity: O(1)
# - Auxiliary space: O(1)
# this function's time complexity is O(1) because the size of input does not matter only one operation is being performed each time

#---- Task B – O(n)
# Calculate the sum of all elements without using sum().
print("Tack B")
def _Sum(n):
    total = 0
    for num in n:
        total += num
        
    return total

print(f"Sum: {_Sum(n)}")

# - Time complexity: O(n)
# - Auxiliary space: O(1)
# this function's time complexity is O(n) because as the size of input increases the no. of operations also increases


#---- Task C – O(n²)
# Print all possible pairs of elements in a list.
print("Tack C")
def possible_pairs(n):
    pairs = []
    
    for i in range(len(n)):
        for k in range(len(n)):
            pairs.append([n[i],n[k]])
            
    return pairs

pairs = possible_pairs(n)
print(f"Possible pairs:({len(pairs)}) \n { pairs}")


# - Time complexity: O(n²)
# - Auxiliary space: O(n²), because all pairs are being stored in a list. If we print the pairs then the space would O(1)
# this function's time complexity is O(n²) because there are 2 loops(outer and inner) both run (n)times. For each Iteration of outer loop the inner loop performs (n) operations which makes the time complexity O(n²). 