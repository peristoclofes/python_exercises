#Exercise 10: Merge two lists using the following condition
import time
start_time = time.time()

import numpy as np

list1 = np.array([10, 20, 25, 30, 35])
list2 = np.array([40, 45, 60, 75, 90])

pair1 = list1[list1 % 2 != 0]
pair2 = list2[list2 % 2 == 0]

merge_list = np.concatenate((pair1, pair2))
print(merge_list)


end_time = time.time()
execution_time = round((end_time - start_time), 5)

print(f"Execution time: {execution_time} seconds")
