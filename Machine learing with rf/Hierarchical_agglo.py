import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import dendrogram, linkage


x = np.array([[2,3],[3,3],[3,4],
              [5,7],[6,5],[7,6],
              [8,7],[8,8],[8,5],
              [10,10],[11,10],[11,11]])

z = linkage(x, method='ward')


dendrogram(z)
plt.title('Hierarchical Clustering Dendrogram')
plt.xlabel('Sample Index')
plt.ylabel('Distance')
plt.show()