#Given two lists of numbers, write Python code to create a new list containing odd numbers from the first list and even numbers from the second list.
import time
start_time = time.time()

import numpy as np
list1 = np.array([10, 20, 25, 30, 35])
list2 = np.array([40, 45, 60, 75, 90])



odd = []

for i in list1 :
    if i % 2 != 0 :
        odd.append(i)
    else : 
        continue


even = []
for i in list2 :
    if i % 2 == 0 :
        even.append(i)
    else : 
        continue


list3 = np.append(odd, even)

print(list3)


end_time = time.time()
execution_time = round((end_time - start_time), 5)

print(f"Execution time: {execution_time} seconds")

