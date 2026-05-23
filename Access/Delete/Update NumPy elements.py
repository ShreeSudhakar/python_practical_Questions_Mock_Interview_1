import numpy as np
arr = np.array([1, 2, 3, 4, 5])
# Update
arr[0] = 10
# Delete index 2
arr = np.delete(arr, 2)
print(arr)
