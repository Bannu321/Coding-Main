import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans


data = pd.DataFrame({"Quantiy":[2,1,3,1,2,1,2,1,1,2],"Price":[10.99,24.99,10.99,49.99,10.99,24.99,24.99,49.99,10.99,49.99]})

x = data.iloc[:, [0,1]].values

wcss = []
for i in range(1,11):
    kmeans = KMeans(n_clusters=i, init='k-means++',random_state=42)
    kmeans.fit(x)
    wcss.append(kmeans.inertia_)


plt.figure(1)
plt.plot(range(1,11), wcss)
plt.title("Elbow Method")
plt.xlabel("Number of clusters")
plt.ylabel('WCSS')

# From this graph we can identigy it saturates form 5 clusters.
# plt.show()


kmeans = KMeans(n_clusters=3, init='k-means++',random_state=42)
y = kmeans.fit_predict(x)


plt.figure(2)

plt.scatter(x[y == 0, 0], x[y == 0, 1], s=100, c='red', label='Cluster 1') 
plt.scatter(x[y == 1, 0], x[y == 1, 1], s=100, c='blue', label='Cluster 2') 
plt.scatter(x[y == 2, 0], x[y == 2, 1], s=100, c='green', label='Cluster 3') 
# plt.scatter(x[y == 3, 0], x[y == 3, 1], s=100, c='cyan', label='Cluster 4') 
# plt.scatter(x[y == 4, 0], x[y == 4, 1], s=100, c='magenta', label='Cluster 5') 
plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], s=300, c='yellow', label='Centroids') 
plt.title('Clusters of customers') 
plt.xlabel('Annual Income (k$)') 
plt.ylabel('Spending Score (1-100)') 
plt.legend() 
plt.show()
