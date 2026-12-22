

\# Q21 - Big-O Complexity Analysis



\## Objective

Understand how algorithm performance changes as input size increases.



\## Snippet A - Constant Time



```python

def example\_a(n):

&#x20;   print(n\[0])

```



Time Complexity: O(1)



Reason: Accessing an element by index takes constant time.



\## Snippet B - Linear Time



```python

def example\_b(n):

&#x20;   for i in n:

&#x20;       print(i)

```



Time Complexity: O(n)



Reason: The loop visits every element once.



\## Snippet C - Quadratic Time



```python

def example\_c(n):

&#x20;   for i in n:

&#x20;       for j in n:

&#x20;           print(i, j)

```



Time Complexity: O(n²)



Reason: Two nested loops each iterate n times.



\## Snippet D - Constant Time



```python

def example\_d(n):

&#x20;   for i in range(5):

&#x20;       print(i)

```



Time Complexity: O(1)



Reason: The loop always executes exactly five times, regardless of input size.



\## Snippet E - Logarithmic Time



```python

def example\_e(n):

&#x20;   i = 1

&#x20;   while i < len(n):

&#x20;       i \*= 2

```



Time Complexity: O(log n)



Reason: The value of i doubles in every iteration.



\## What I learned



\- O(1): Constant operations.

\- O(n): One traversal.

\- O(n²): Nested loops.

\- O(log n): Repeatedly reducing or multiplying the search range.



