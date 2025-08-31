# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt


# df = pd.read_csv("House Price Prediction Dataset.csv")

# df.dropna(inplace=True)
# # print(df)

# x = df.iloc[:,1].values*df.iloc[:,4].values
# y = df.iloc[:,9].values/df.iloc[:,4].values

# plt.figure(1)
# plt.scatter(x,y)
# # plt.boxplot(x)
# # plt.figure(2)
# # plt.scatter(y)
# # plt.boxplot(y)
# # plt.figure(3)
# # plt.bar(x,y)

# plt.show()




# import pandas as pd

# # Step 1: Load the dataset
# df = pd.read_csv("combined_data.csv")

# # Step 2: Drop rows where 'label' is not 0 or 1
# df = df[df['label'].isin([0, 1])]

# # Step 3: Extract numerical features (example: message length, word count)
# df['length'] = df['text'].apply(len)
# df['word_count'] = df['text'].apply(lambda x: len(str(x).split()))

# # Step 4: Set up features and labels
# X = df[['length', 'word_count']]
# y = df['label']

# # Optional: Sanity check
# print("X shape:", X.shape)
# print("y shape:", y.shape)



from sklearn.datasets import load_iris
import pandas as pd



iris = load_iris()

# df = pd.DataFrame(data=iris)
print(iris)