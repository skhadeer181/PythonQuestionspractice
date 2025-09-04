import numpy as np

# numpy array accepts same datatype
# a=np.array([1,2,3,4,])
# print(a*5)

# Array properties
# dtype → ensures fast math.
# shape → rows × cols (very important in ML & Pandas).
# ndim → 1D, 2D, 3D data handling.
# size → quick check of how many elements exist.

# print(a.dtype)   # data type (int32, float64 etc.)
# print(a.shape)   # shape (like dimensions of a matrix)
# print(a.ndim)    # number of dimensions
# print(a.size)    # total number of elements

# Fast Creators
#
# NumPy gives shortcuts to quickly make arrays without typing all numbers.

# np.arange(start, stop, step)

# print(np.arange(0,10,2))

# linspace

# start → where to begin
# stop → where to end (inclusive by default ✅)
# num → how many numbers you want in between
# So np.linspace(0, 1, 5) means:
#  Give me 5 evenly spaced numbers from 0 to 1 (inclusive).
# good in plotting, simulations
# print(np.linspace(5, 15, 3))

# 👉 Quick way to create placeholders.
# np.zeros & np.ones
# print(np.zeros((2,3)))  # np.zeros(row,column)
# [[0. 0. 0.]
#  [0. 0. 0.]]
# print(np.ones((2,3)))
# [[1. 1. 1.]
#  [1. 1. 1.]
#  [1. 1. 1.]]

# np.full fill all values
# print(np.full((2,3),3))

# Random numbers
# without seed every time differnet patter
# print(np.random.randint(1,100,(2,3)))
# # with seed it will bring data based on same pattern
# print(np.random.seed(0))
# print(np.random.randint(1,100,(2,3)))


# a = np.array([1,2,3])
# b = np.array([4,5,6])
#
# print(a + b)   # [5 7 9]
# print(a * b)   # [ 4 10 18]
# print(a ** 2)  # [1 4 9]   a power 2
#
# print(a @ b)   # 32 (dot product)   (1×4)+(2×5)+(3×6)

# 7. Aggregations
# arr = np.arange(1, 11)  # 1 to 10
# print(arr)
# print(arr.sum())   # 55
# print(arr.mean())  # 5.5
# print(arr.min())   # 1
# print(arr.max())   # 10
# print(arr.std())   # 2.87 std means standard devion


# Day-1 Homework (Practice in PyCharm)
#
# Create an array from 1 → 100. Print:
# a=np.arange(1,100)
# print(a)
# # mean
# print(a.mean())
# # sum
# print(a.sum())
# # standard deviation
# print(a.std())
# # Create a 5×5 matrix filled with 7.
# print(np.full((5,5),7))
# # Generate 10 evenly spaced numbers between 0 and 5.
# print(np.linspace(0,5,10))
# # Create a 3×3 random matrix of integers from 1 to 20.
# print(np.random.seed(0))
# print(np.random.randint(0,100,(2,3)))
# # Write the difference between np.arange and np.linspace in your own words.
# # np.arange() is basicaly arange number if any step there it will add
# # np.linespace is something space btw numbers divide based only number in last

#
# print(np.array([1,2,3,4,5]))
# print(np.arange(0,10,2))
# print(np.linspace(0,5,10))
# print(np.full((3,3),5))
# print(np.zeros((3,3)))
# print(np.ones((1,3)))
# print(np.random.seed(0))
# print(np.random.randint(0,100,(2,3)))
#
# a = np.array([1,2,3])
# b = np.array([4,5,6])
# print(a+b)
# print(a*b)
# print(a ** b)
# print(np.sum(a+b))
#
# c=np.arange(0,10)
#
# print(c.sum())
# print(c.mean())
# print(c.min())
# print(c.max())
# print(c.std())


# Day-1 (NumPy Basics) Revision Questions
#
# Create an array of numbers from 1 to 20.
# s=np.arange(1,21)
# print(s)
#
# Find the mean, sum, min, max, std.
# print(s.mean())
# print(s.sum())
# print(s.min())
# print(s.max())
# print(s.std())
# Create a 5×5 matrix filled with 9.
print(np.full((5,5),9))
# Generate 8 evenly spaced numbers between 0 and 2.
print(np.linspace(0,2,8))
# Create a 3×3 random matrix of integers between 1 and 10.
print(np.array([[1,2,3],
                [3,4,5],
                [6,7,8]]))
# Difference: explain in your own words the difference between:
#
# np.arange(0,10,2)
# np.arrange is start and stop and 2 is steps how much to get
# # np.linspace(0,10,5)
# np.linspace strat and stop 5 is how many numner you want btw them