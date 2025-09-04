# NumPy Indexing, Slicing & Broadcasting
from idlelib.replace import replace

import numpy as np
a = np.arange(10)   # [0 1 2 3 4 5 6 7 8 9]

# print(a[0])     # first element → 0
# print(a[3])     # fourth element → 3
# print(a[-1])    # last element → 9

# Slicing (get ranges)

# print(a[2:7])    # elements 2 to 6 → [2 3 4 5 6]
# print(a[:5])     # first 5 elements → [0 1 2 3 4]
# print(a[5:])     # from 5 to end → [5 6 7 8 9]
# print(a[::2])    # step of 2 → [0 2 4 6 8]

# Step 3: Indexing in 2D arrays (Matrix)
M = np.array([[1,2,3],
              [4,5,6],
              [7,8,9]])

# print(M[0,0])    # element at row0,col0 → 1
# print(M[1,2])    # row1,col2 → 6
# print(M[:,0])    # first column → [1 4 7]
# print(M[0,:])    # first row → [1 2 3]
# print(M[:2,:2])  # top-left 2x2 → [[1 2] [4 5]]


# Small test for you:
# What do you think these will print?
#
# M[:,2]
# [3,6,9]
# M[1,:]
# [4,5,6]
# M[1:3,1:3]
# [5,6,8,9]

# Boolean Masking (Filtering)
x = np.arange(1,11)   # [1 2 3 4 5 6 7 8 9 10]

# print(x[x>5])      # [ 6  7  8  9 10]
# print(x[x %2==0])  # [ 2  4  6  8 10]



# Conditional Replacement (np.where)
# print(np.where(x > 5, 1, 0))


# Broadcasting (Powerful!)
#
# 👉 Rule: NumPy can operate on arrays with different shapes,
# as long as dimensions are compatible (match or =1).


# A = np.array([[1,2,3],
#               [4,5,6]])
# row=np.array([1,5,6])
# column=np.array([2],
#                 [4]
#                 )
# print(A+row)
#
# print(A+column)

# print((A - A.mean(axis=0)) / A.std(axis=0))

# print(A.sum(axis=0))
# print(A.sum(axis=1))

# axis=0 → collapse rows, keep columns → “column-wise operation”
#
# axis=1 → collapse columns, keep rows → “row-wise operation”


# Day-2 Homework (practice in PyCharm)


# # Make numbers 1–50.
# number=np.arange(1,50)
#
# # Select all even numbers.
# print(number[number%2==0 ])
# # Select numbers between 20–30.
# print(number[20:30])
# # Replace numbers greater than 25 with 0 using np.where.
# print(np.where(number>25,0,1)) #if and else have to write
# # Create 3×3 matrix (1–9). Extract:
# att=np.array([[1,2,3],
#            [4,5,6],
#             [7,8,9]])
# # First row
# print(att[0,:])
# # First column
# print(att[:,0])
# # Top-left 2×2 submatrix
# print(att[:2,:2])
# # Create a 2×3 matrix and a 1×3 row array.
# n=np.array([[1,2,3],
#             [4,5,6]])
# c=np.array(([2,6,8]))
# # Add them (broadcasting).
# print(n+c)
# # Standardize column-wise → (A - mean)/std.
# print(n-n.mean(axis=1)/n.std())


# # Create numbers 1–100.
at=np.arange(1,101)
# print(at)
# # Select all multiples of 7.
# print(at[at%7==0])
# # Replace numbers divisible by 5 with -1.
# print(np.where(at%5==0,-1,at))
# # Create matrix:
#
# X = np.array([[2,4,6],
#               [1,3,5],
#               [7,9,11]])
#
#
# Extract the last column.
# print(X[:,2])
# # Extract the bottom row.
# print(X[2,:])
# # Extract the submatrix:
#
# # [[3 5]
# #  [9 11]]
# print(X[1:,1:])
# #
# # Broadcasting:
# #
# # Create a 3×3 matrix of numbers 1–9.
# att=np.array([[1,2,3],
#            [4,5,6],
#             [7,8,9]])
# # Add [10,20,30] to each row.
# row=[10,20,30]
# print(att+row)
# # Multiply each column by [1,2,3].
# column=[1,2,3]
# print(att * column)

# Day‑2 extra mini‑practice (quick wins)
#
# # From at = 1..100, print numbers that are (even AND multiple of 3).
# print(at[(at%2==0) & (at%3==0)])
# # Replace numbers < 10 → -10, 10–90 → unchanged, > 90 → 999 using np.select.
# print(np.where(at<10,10,at))
# # Make B = [[10,0,10],[0,10,0],[10,0,10]]. Add it to att and then standardize columns:


# A = np.array([[10,20,30,40],
#               [50,60,70,80],
#               [90,100,110,120]])
# # Extract the second row.
# print(A[2,:])
# # Extract the last column.
# print(A[:,3])
# # Extract the submatrix:
# # [[60 70]
# #  [100 110]]
# print(A[1:,1:3])

# Q2. Boolean Masking
#
# Create numbers from 1 to 30:
# print(np.arange(1,31))
# arr = np.arange(1,31)
# #
# #
# # Select all numbers that are divisible by 5.
# print(arr[arr%5==0])
# # Select all numbers that are even AND greater than 20.
# print(arr[(arr%2==0) & (arr>20)])
# # Replace all numbers less than 10 with -1 (using np.where).
# print(np.where(arr<10,-1,arr))

# Q3. Broadcasting
B = np.array([[1,2,3],
              [4,5,6]])
row = np.array([10,20,30])
col = np.array([[100],
                [200]])


# # Add row to B.
# print(B+row)
# # Add col to B.
# print(B+col)
#
# # Multiply B by [1,2,3].
# print(B * [1,2,3])


x = np.array([2,3,4])
y = np.array([5,6,7])
print(x*y)
print(x @ y)
# What is x * y?
#
# What is x @ y?
# 👉 Explain the difference in one line.