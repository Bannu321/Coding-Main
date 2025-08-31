import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score,classification_report
from sklearn.feature_extraction.text import CountVectorizer


data = pd.read_csv("combined_data.csv")
df = pd.DataFrame(data=data)
# df.dropna(inplace=True)
df = df[df['label'].isin([0, 1])]

df['length'] = df['text'].apply(len)
df['word_count'] = df['text'].apply(lambda x_len: len(str(x_len).split()))

print(df.head())
x_len = df[['length','word_count']]
y = df['label']

# x_len = np.array(x_len)
# y = np.array(y)

ham = df.iloc[:,0].value_counts()[0]
spam = df.iloc[:,0].value_counts()[1]


# print(len(x_len),len(y))
# print(len(df['length']))
# print(len(df['word_count']))




from sklearn.model_selection import train_test_split

x_len_train, x_len_test, y_train, y_test = train_test_split(x_len,y, test_size=0.3,random_state=0)

# x_len_train = x_len_train.reshape(-1,1)
# x_len_test = x_len_test.reshape(-1,1)
# y_train = y_train.reshape(-1,1)
# y_test = y_test.reshape(-1,1)

# vectorizer = CountVectorizer()
# x_len_train_vec = vectorizer.fit_transform(x_len_train)
# x_test_vec = vectorizer.transform(x_len_test)


# from sklearn.naive_bayes import MultinomialNB

# lm = MultinomialNB()

# lm.fit(x_len_train_vec,y_train)

# y_p = lm.predict(x_test_vec)

from sklearn.linear_model import LogisticRegression

lm = LogisticRegression()

lm.fit(x_len_train,y_train)

y_p = lm.predict(x_len_test)


acc = accuracy_score(y_p,y_test)
print(f"Accuracy: {acc:.2f}")

print('Classification Report:\n',classification_report(y_test,y_p))

# Plot the training data
plt.scatter(x_len_train['length'],x_len_train['word_count'], c = y_train, cmap="viridis",marker="o",s= 200,linewidths=3,label="Train Data")
# Creatr a meshgrid for the decision boundary
xx, yy = np.meshgrid(np.linspace(x_len['length'].min(),x_len['length'].max(), 100), np.linspace(x_len['word_count'].min(),x_len['word_count'].max(), 100))
z = lm.predict(np.c_[xx.ravel(), yy.ravel()])
z = z.reshape(xx.shape)

# plot decision boundry
plt.contour(xx, yy , z, alpha = 0.9, cmap='viridis')

# Add labels and title
plt.xlabel('length')
plt.ylabel('word_count')

plt.title("Logistic Regression Decision Boundary")

plt.legend()

# Plot the test data
plt.figure(2)
plt.scatter(x_len_test['length'],x_len_test['word_count'], c = y_test, cmap="viridis",marker="X",s= 200,linewidths=3,label="Test Data")

# Creatr a meshgrid for the decision boundary
xx, yy = np.meshgrid(np.linspace(x_len['length'].min(),x_len['length'].max(), 100), np.linspace(x_len['word_count'].min(),x_len['word_count'].max(), 100))
z = lm.predict(np.c_[xx.ravel(), yy.ravel()])
z = z.reshape(xx.shape)

# plot decision boundry
plt.contour(xx, yy , z, alpha = 0.1, cmap='viridis')

# Add labels and title
plt.xlabel('length')
plt.ylabel('word_count')

plt.title("Logistic Regression Decision Boundary")

plt.legend()

plt.show()







# plt.bar(['Ham', 'Spam'], [ham, spam], color=['skyblue', 'salmon'])
# plt.title("Count of Ham vs Spam Messages")
# plt.xlabel("Message Type")
# plt.ylabel("Number of Messages")
# plt.show()