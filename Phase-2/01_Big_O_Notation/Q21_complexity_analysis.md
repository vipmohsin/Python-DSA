Q21 - Big-O Complexity Analysis
Objective:
Understand how algorithm performance changes as input size increases.


---- Snippet A - Constant Time
def example(n):
    print(n\[0])

Time Complexity: O(1)
Reason: Accessing an element by index takes constant time.


---- Snippet B - Linear Time
def example(n):
    for i in n:
        print(i)

Time Complexity: O(n)
Reason: The loop visits every element once.


---- Snippet C - Quadratic Time
def example(n):
for i in n:
    for j in n:
         print(i, j)

Time Complexity: O(n²)
Reason: Two nested loops each iterate n times.


---- Snippet D - Constant Time
def example(n):
    for i in range(5):
        print(i)

Time Complexity: O(1)
Reason: The loop always executes exactly five times, regardless of input size.


---- Snippet E - Logarithmic Time
def example(n):
    i = 1
    while i < len(n):
        i \*= 2

Time Complexity: O(log n)
Reason: The value of i doubles in every iteration.

What I learned:

O(1): Constant operations.
O(n): One traversal.
O(n²): Nested loops.
O(log n): Repeatedly reducing or multiplying the search range.
