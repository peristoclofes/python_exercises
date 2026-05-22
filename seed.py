import matplotlib.pyplot as plt
import numpy as np

number_ran = np.random.seed(2000026)

normal_ran = np.random.normal(loc=4, scale=2.5, size=200)

print(normal_ran)

plt.hist(normal_ran, bins=np.arange(0, 8.05, 0.1))
plt.show()
