# 50 Most Important NumPy Code Examples

import numpy as np

# 1. Create arrays from lists
arr = np.array([1, 2, 3, 4, 5])

# 2. Create arrays with zeros
zeros = np.zeros(5)

# 3. Create arrays with ones
ones = np.ones((3, 3))

# 4. Create arrays with random values
rand_arr = np.random.rand(5)

# 5. Create arrays with arange
range_arr = np.arange(0, 10, 2)

# 6. Create arrays with linspace
linear_space = np.linspace(0, 1, 5)

# 7. Create identity matrix
identity = np.eye(4)

# 8. Array shape and dtype
shape = arr.shape
dtype = arr.dtype

# 9. Reshape arrays
reshaped = np.arange(12).reshape(3, 4)

# 10. Flatten arrays
flat = reshaped.flatten()

# 11. Basic indexing
element = arr[0]
slice_arr = arr[1:4]

# 12. Boolean indexing
bool_idx = arr[arr > 2]

# 13. Fancy indexing
fancy = arr[[0, 2, 4]]

# 14. Array concatenation
concat = np.concatenate([arr, arr])

# 15. Array stacking - vertical
vstacked = np.vstack([arr, arr])

# 16. Array stacking - horizontal
hstacked = np.hstack([arr, arr])

# 17. Mathematical operations
add = arr + 10
multiply = arr * 2
power = arr ** 2

# 18. Universal functions (ufuncs)
sqrt = np.sqrt(arr)
exp = np.exp(arr)
log = np.log(arr)

# 19. Statistical operations - mean
mean = np.mean(arr)

# 20. Statistical operations - median
median = np.median(arr)

# 21. Statistical operations - std
std = np.std(arr)

# 22. Statistical operations - variance
var = np.var(arr)

# 23. Statistical operations - min/max
min_val = np.min(arr)
max_val = np.max(arr)

# 24. Sum and product
total = np.sum(arr)
product = np.prod(arr)

# 25. Dot product
dot = np.dot(arr, arr)

# 26. Transpose
matrix = np.array([[1, 2], [3, 4]])
transposed = matrix.T

# 27. Matrix multiplication
result = np.dot(matrix, matrix)

# 28. Broadcasting
broadcasted = arr + np.array([10])

# 29. Copy arrays
copy = arr.copy()

# 30. Unique values
unique_vals = np.unique([1, 2, 2, 3, 3, 3])

# 31. Sort arrays
sorted_arr = np.sort(arr)

# 32. Element-wise comparison
comparison = arr == 3

# 33. Where condition
where_result = np.where(arr > 2)

# 34. Clip values
clipped = np.clip(arr, 2, 4)

# 35. Angle and magnitude (complex)
angles = np.angle(np.array([1+1j, 1-1j]))
magnitudes = np.abs(np.array([1+1j, 1-1j]))

# 36. Cumulative operations
cumsum = np.cumsum(arr)
cumprod = np.cumprod(arr)

# 37. Diff and gradient
diff = np.diff(arr)
gradient = np.gradient(arr)

# 38. Normalization
normalized = (arr - np.min(arr)) / (np.max(arr) - np.min(arr))

# 39. Percentile
percentile = np.percentile(arr, 75)

# 40. Correlation coefficient
corr = np.corrcoef(arr, arr[::-1])

# 41. Histogram
hist, bins = np.histogram(arr, bins=5)

# 42. Meshgrid
x = np.arange(3)
y = np.arange(3)
grid_x, grid_y = np.meshgrid(x, y)

# 43. Diagonal extraction
diag = np.diag(matrix)

# 44. Trace of matrix
trace = np.trace(matrix)

# 45. Determinant
det = np.linalg.det(matrix)

# 46. Inverse of matrix
inv = np.linalg.inv(matrix)

# 47. Eigenvalues and eigenvectors
eigvals, eigvecs = np.linalg.eig(matrix)

# 48. SVD decomposition
u, s, vh = np.linalg.svd(matrix)

# 49. Matrix norms
norm = np.linalg.norm(matrix)

# 50. Solve linear equations
# For Ax = b: solution = np.linalg.solve(A, b)
b = np.array([1, 2])
solution = np.linalg.solve(matrix, b)