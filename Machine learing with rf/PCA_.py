import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

data = load_iris()

# data = pd.DataFrame(data= df)

x = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series(data.target, name='species')



sc = StandardScaler()
x_sc = sc.fit_transform(x)

n_comp = 2
pca = PCA(n_components=n_comp)
principle_omp = pca.fit_transform(x_sc)

pri_df = pd.DataFrame(data=principle_omp,columns=['PC1',"PC2"])


pri_df['species'] = y.values

e_v_r = pca.explained_variance_ratio_
print("Explained Variance Ratio: ", e_v_r)

targets = np.unique(y)
colors = ['r','g','b']
for target, color in zip(targets, colors):
    i_toKeep = pri_df['species'] == target
    plt.scatter(pri_df.loc[i_toKeep, 'PC1'], pri_df.loc[i_toKeep, 'PC2'], c=color,s =50 )

plt.xlabel("Principle Component 1")
plt.ylabel("Principle Component 2")
plt.legend(targets)
plt.title("PCA of Iris Dataset")
plt.grid()
plt.show()