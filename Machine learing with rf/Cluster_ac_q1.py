import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram

data = pd.read_csv("cluster_q1.csv")

x = data.iloc[:,[1,2]].values

from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
x_scaled = sc.fit_transform(x)

z = linkage(x_scaled, method='ward')


plt.figure(1)
dendrogram(z)
# plt.scatter(x)
plt.title('Hierarchical Clustering Dendrogram')
plt.ylabel('Annual income')
plt.xlabel('Spending Score')

from sklearn.cluster import AgglomerativeClustering
import seaborn as sns

cluster = AgglomerativeClustering(n_clusters=3, metric='euclidean', linkage='ward')
y_p = cluster.fit_predict(x_scaled)

data['Cluster'] = y_p

plt.figure(2)
sns.scatterplot(x=data.iloc[:,1].values, y=data.iloc[:,2].values, hue=data['Cluster'], palette='Set2', s=100)
plt.title("Customer Clusters (Agglomerative Hierarchical Clustering)")
plt.grid(True)
plt.show()


plt.show()