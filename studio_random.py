import numpy as np
import matplotlib.pyplot as plt
randoms = np.random.beta(a=1, b=1, size=5000)

plt.hist(randoms, bins=np.arange(0, 1.05, 0.05))
plt.show()
