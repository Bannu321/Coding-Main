import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score,classification_report
from sklearn.datasets import load_iris


iris = load_iris()
x,y = iris.data,iris.target


# print(x)
# print(x_v)
# print(y)


from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.2,random_state=42)


scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

x_v = x_train[:, [0, 1]]

from sklearn.svm import SVC

sv = SVC(kernel='linear',C=1.0)
sv.fit(x_train,y_train)


y_p = sv.predict(x_test)

acc = accuracy_score(y_test,y_p)

print(f"Accuracy: {acc:.2f}")

#  Display classificatin report

print('Classification Report:\n',classification_report(y_test,y_p))


h = 0.2 # setp size of the mesh
x_min, x_max = x_v[:, 0].min() - 1,x_v[:, 0].max() + 1
y_min, y_max = x_v[:, 0].min() - 1,x_v[:, 0].max() + 1

xx, yy = np.meshgrid(np.arange(x_min,x_max,h),np.arange(y_min,y_max,h))

#  train a new svm model using only two features

svm_2d = SVC(kernel='linear',C=1.0)
svm_2d.fit(x_v,y_train)

z = svm_2d.predict(np.c_[xx.ravel(),yy.ravel()])
z = z.reshape(xx.shape)
print("ok1")


plt.contour(xx, yy, z ,cmap = plt.cm.coolwarm, alpha = 0.3)
print("ok2")
plt.scatter(x_v[:,0],x_v[:,1],c = y_train,cmap=plt.cm.coolwarm)
print("ok3")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.title(f"SVM Decision Boundary (2D) {acc:.2f}")
# plt.legend()
plt.show()