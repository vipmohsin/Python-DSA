"""
Q16: Find the second-largest distinct number without sorting the list.

Problem:
Find the second-largest distinct number without sorting the list.

Sample input:
10 20 5 8 20

Expected output:
10

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here
n=[10,20,5,8,20,15]
# n=[]
# n = [-10, -20, -5, -8]
if len(n) <2:
    print("No Second largest value")
else:
        
    largest = n[0]
    second_largest = None
    for i in range(1,len(n)):
        if n[i] > largest:
            second_largest = largest
            largest = n[i]
        elif n[i] != largest and (second_largest is None or n[i] > second_largest):
            second_largest = n[i]   
            

    if second_largest is None:
        print("No Second largest value") 
    else:
        print(f"second largest Num: {second_largest}")


# - Time: O(n) — one traversal.
# - Auxiliary space: O(1) — only two variables.