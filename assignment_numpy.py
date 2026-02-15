import numpy as np 

#Task 1
print("----------------\nTask 1\n----------------\n")
temp_celsius = np.array([22, 25, 28, 24, 26])
temp_farenhiet = (temp_celsius * 1.8) + 32

print(f"Temperature-Celsius : {temp_celsius}\nTemperature-Farenhiet : {temp_farenhiet}\n")
average = np.mean(temp_farenhiet)
print(f"Average Temperature in Farenheit : {average}")

#Task 2
print("----------------\nTask 2\n----------------\n")

test_scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

print(test_scores.shape)
print(test_scores.size)
high = np.max(test_scores)
low = np.min(test_scores)
print(f"Highest Score: {high}")
print(f"Lowest Score: {low}")
print(f"Range: {high - low}")

#Task 3
print("----------------\nTask 3\n----------------\n")

import time 

np_array = np.arange(1,50001)
py_list = list(range(1,50001))

np_start = time.time()
np_sum = np.sum(np_array)
np_end = time.time()
np_time = np_end - np_start

py_start = time.time()
py_sum = sum(py_list)
py_end = time.time()
py_time = py_end - py_start

print(f"Numpy Sum : {np_sum}\nList Sum : {py_sum}")
print("Numpy Time Taken : {:.4f}".format(np_time))
print("Python List Time Taken : {:.4f}".format(py_time))

speed = py_time / np_time
print("NumPy is {:.2f}x faster".format(speed))