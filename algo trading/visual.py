import matplotlib.pyplot as plt
import numpy as np

c = np.array([2,4,5,1,3])
p = np.array([5,1,2,3,4])
s = np.array([2,3,5,4,1])

plt.plot(c,color="blue")
plt.plot(p,color="red")
plt.plot(s,color="green")
plt.show()