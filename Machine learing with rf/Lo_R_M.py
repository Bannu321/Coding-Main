import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score,classification_report

iris = load_iris()
data = pd.DataFrame(data = np.c_[iris['data'], iris['target']], columns=iris['feature_names']+['target'])

print(data.head())


# Prepare the Data
# Selecting two features

x = data[['sepal length (cm)', 'sepal width (cm)']]
y = (data['target'] == 2).astype(int) # Binary classification : Iris-Virginica or not


from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.2,random_state=42)

from sklearn.linear_model import LogisticRegression

# Creating a logistic regression model
model = LogisticRegression()

# Train the model on the training data
model.fit(x_train,y_train)

# Make predictions on the test data
y_p = model.predict(x_test)


#  Evaluate the model

# calculate accuracy

acc = accuracy_score(y_test,y_p)

print(f"Accuracy: {acc:.2f}")

#  Display classificatin report

print('Classification Report:\n',classification_report(y_test,y_p))


#  Visulaize the decision 

plt.figure(1)

# Plot the training data
plt.scatter(x_train['sepal length (cm)'],x_train['sepal width (cm)'], c = y_train, cmap="viridis",marker="o",s= 200,linewidths=3,label="Train Data")
# Creatr a meshgrid for the decision boundary
xx, yy = np.meshgrid(np.linspace(x['sepal length (cm)'].min(),x['sepal length (cm)'].max(), 100), np.linspace(x['sepal width (cm)'].min(),x['sepal width (cm)'].max(), 100))
z = model.predict(np.c_[xx.ravel(), yy.ravel()])
z = z.reshape(xx.shape)

# plot decision boundry
plt.contour(xx, yy , z, alpha = 0.3, cmap='viridis')

# Add labels and title
plt.xlabel('sepal Length (cm)')
plt.ylabel('sepal width (cm)')

plt.title("Logistic Regression Decision Boundary")

plt.legend()

# Plot the test data
plt.figure(2)
plt.scatter(x_test['sepal length (cm)'],x_test['sepal width (cm)'], c = y_test, cmap="viridis",marker="X",s= 200,linewidths=3,label="Test Data")

# Creatr a meshgrid for the decision boundary
xx, yy = np.meshgrid(np.linspace(x['sepal length (cm)'].min(),x['sepal length (cm)'].max(), 100), np.linspace(x['sepal width (cm)'].min(),x['sepal width (cm)'].max(), 100))
z = model.predict(np.c_[xx.ravel(), yy.ravel()])
z = z.reshape(xx.shape)

# plot decision boundry
plt.contour(xx, yy , z, alpha = 0.3, cmap='viridis')

# Add labels and title
plt.xlabel('sepal Length (cm)')
plt.ylabel('sepal width (cm)')

plt.title("Logistic Regression Decision Boundary")

plt.legend()

plt.show()
