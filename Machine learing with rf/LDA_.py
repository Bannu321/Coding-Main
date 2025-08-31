import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.datasets import load_iris
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA


data = load_iris()

x = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.DataFrame(data.target ,columns=['species'])

sc = StandardScaler()
x_sc = sc.fit_transform(x)

lE = LabelEncoder()
y_e = lE.fit_transform(y)

lda = LDA(n_components=2)
x_l = lda.fit_transform(x_sc,y_e)

lda_df = pd.DataFrame(data=x_l, columns=['LDA1','LDA2'])
lda_df['target'] = y.values


plt.figure(1)
targets = np.unique(y)
colors = ['r','g','b']

for target, color in zip(targets, colors):
    i_toKeep = lda_df['target'] == target
    plt.scatter(lda_df.loc[i_toKeep, 'LDA1'],lda_df.loc[i_toKeep, 'LDA2'], c = color, s = 50)

plt.xlabel('LD1') 
plt.ylabel('LD2') 
plt.legend(targets) 
plt.title('LDA of Iris Dataset') 
plt.grid() 
plt.show() 
 