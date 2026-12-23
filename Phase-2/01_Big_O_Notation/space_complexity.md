# Q28–Q31 - Space Complexity Analysis

## Objective:
Understand how much additional memory an algorithm uses as input size increases. Learn the difference between time complexity and auxiliary space complexity.

---

## Q28 - Linear Time, Constant Space

**Code:**
```python
def example(n):
    total = 0

    for num in n:
        total += num

    return total
```

**Time Complexity:** O(n)

**Auxiliary Space Complexity:** O(1)

**Reason:**
The loop visits every element once, so time complexity is O(n). Only one extra variable, `total`, is used regardless of the input size, so auxiliary space complexity is O(1).

---

## Q29 - Linear Time, Linear Space

**Code:**
```python
def example(n):
    result = []

    for num in n:
        result.append(num * 2)

    return result
```

**Time Complexity:** O(n)

**Auxiliary Space Complexity:** O(n)

**Reason:**
The loop visits every element once, so time complexity is O(n). A new list is created, and one element is added for every input element. Therefore, the additional memory grows with the input size.

---

## Q30 - Quadratic Time, Quadratic Space

**Code:**
```python
def example(n):
    result = []

    for i in range(len(n)):
        for j in range(len(n)):
            result.append([n[i], n[j]])

    return result
```

**Time Complexity:** O(n²)

**Auxiliary Space Complexity:** O(n²)

**Reason:**
There are two nested loops. The outer loop runs n times, and the inner loop also runs n times for every outer iteration. Therefore, n × n operations are performed.

Each iteration also adds a pair to the result list. The list stores n² pairs, so auxiliary space complexity is O(n²).

**Example:**
If the input contains 5 elements:

5 × 5 = 25 pairs.

---

## Q31 - Sequential Loops, Linear Time and Space

**Code:**
```python
def example(n):
    result = []

    for i in range(len(n)):
        result.append(n[i])

    for j in range(len(n)):
        print(n[j])

    return result
```

**Time Complexity:** O(n)

**Auxiliary Space Complexity:** O(n)

**Reason:**
Both loops execute separately, one after another.

- First loop: O(n)
- Second loop: O(n)

Total time complexity:

O(n) + O(n) = O(2n) = O(n)

The result list stores n elements, so auxiliary space complexity is O(n).

The second loop does not make the complexity O(n²) because the loops are sequential, not nested.

---

## What I Learned

**Time Complexity:**
- O(1): Constant operations.
- O(n): One traversal of the input.
- O(n²): Two nested loops.
- O(n³): Three nested loops.
- O(log n): Repeatedly doubling or halving a value.
- O(n log n): A linear loop combined with a logarithmic loop.

**Auxiliary Space Complexity:**
- O(1): Uses a fixed amount of extra memory.
- O(n): Uses extra memory that grows linearly with input size.
- O(n²): Uses extra memory that grows quadratically with input size.

**Important Rules:**
1. Sequential loops: Add their time complexities.
2. Nested loops: Multiply their time complexities.
3. Ignore constant factors when expressing Big-O.
4. Keep the dominant term.
5. Creating a new list that grows with input increases auxiliary space.
6. A fixed number of variables generally requires O(1) auxiliary space.

**Difference Between Time and Space Complexity:**

Time complexity measures how the number of operations grows with input size.

Auxiliary space complexity measures how the additional memory used by an algorithm grows with input size.