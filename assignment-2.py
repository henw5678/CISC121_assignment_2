

# given an array A consisting of N integers, returns the number of distinct values in array A.
def distinct(A):
    if not A: return 0 # returns 0 if there's nothing
    A.sort()
    count = 1

    for i in range(1, len(A)): # loop from the second to last index
        if A[i] != A[i-1]: # check for unique value
            count += 1
    return count


# gets the maximum product of three ints
def max_product_of_three(A):
    A.sort()
    p = A[-1]*A[-2]*A[-3] # sums the largest 3 ints
    return p


# triangle
def triangle(A):
    n = len(A)
    if n < 3:
        return 0 # returns 0 if there's not enough numbers to make the triangle

    A.sort()
    for i in range(n - 2):
        if A[i] + A[i + 1] > A[i + 2]: # checks for the triangle
            return 1

    return 0


# find all distinct abs int
def abs_distinct(A):
    distinct = 1

    for i in range(len(A)): # makes the array all positive
        A[i] = abs(A[i])
    A.sort()

    for i in range(1, len(A)):
        if A[i] != A[i-1]: # finds distinct integers
            distinct += 1
    return distinct


# find the min sum of two integers
def min_abs_sum_of_two(A):
    A.sort()
    left, right = 0, len(A) - 1
    min_abs_sum = abs(2 * A[0])

    while left <= right:
        current_sum = A[left] + A[right] # get current sum
        abs_sum = abs(current_sum) # |sum|
        if abs_sum < min_abs_sum: # get lower sum
            min_abs_sum = abs_sum
        if min_abs_sum == 0: # return if you get 0
            return 0
        if current_sum < 0: # incrementing pointers
            left += 1
        else:
            right -= 1

    return min_abs_sum


