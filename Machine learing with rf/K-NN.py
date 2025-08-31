import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score,classification_report
from sklearn.datasets import load_diabetes

d = load_diabetes()

x, y  = d.data, d.target

# • This code efficiently selects the first two features(columns) from the 
#   feature matrix X. 
# • Select only two features (age and BMI) for simplicit

x = x[:,:2]

y_b = (y>140).astype(int)

from sklearn.model_selection import train_test_split

x_train , x_test, y_train, y_test = train_test_split(x,y_b,test_size=0.2,random_state=42)

# Standardize features
scaler = StandardScaler()
x_train_s = scaler.fit_transform(x_train)
x_test_s = scaler.transform(x_test)


from sklearn.neighbors import KNeighborsClassifier

k = 50

km = KNeighborsClassifier(n_neighbors=k)
km.fit(x_train_s,y_train)

y_p = km.predict(x_test_s)

acc = accuracy_score(y_test,y_p)

print(f"Accuracy: {acc:.2f}")

#  Display classificatin report

print('Classification Report:\n',classification_report(y_test,y_p))




plt.figure(figsize=(10, 6)) 
plt.scatter(x_train_s[y_train == 0, 0], x_train_s[y_train == 0, 1], color='blue', label='No Diabetes') 
plt.scatter(x_train_s[y_train == 1, 0], x_train_s[y_train == 1, 1], color='red', label='Diabetes') 
plt.scatter(x_test_s[:, 0], x_test_s[:, 1], color='green', label='Test Set', marker='x', s=100) 
plt.scatter(y_test, y_p, color='yellow', label='Test dai Set', marker='x', s=100) 
plt.title(f'K-NN Classifier - Training Set Results {acc:.2f}') 
plt.xlabel('Feature 1 (Standardized)') 
plt.ylabel('Feature 2 (Standardized)') 
plt.legend() 
plt.show() 
 
 
