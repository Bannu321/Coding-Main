import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

l = [x for x in range(50000,102000,5000)] + [101500]
l.remove(65000)
l.remove(70000)
l.remove(75000)
l.insert(3,77000)
d = {"Exp" : [ x for x in range(1,11)],"Salary" : l}

df = pd.DataFrame(data = d)

x = np.array(d["Exp"])
y = np.array(d["Salary"])

# print(x,y)

from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(x,y,train_size=0.7,random_state=0)

# print(type(x_train))

x_train = x_train.reshape(-1,1)
x_test = x_test.reshape(-1,1)
y_train = y_train.reshape(-1,1)
y_test = y_test.reshape(-1,1)


from sklearn.linear_model import LinearRegression

re = LinearRegression()

re.fit(x_train,y_train)


y_p = re.predict(x_test)
x_p = re.predict(x_train)

plt.figure(1)
plt.scatter(x_train,y_train,color = "green")
plt.plot(x_train,x_p, color="red")
plt.title("Age vs Experience")
plt.xlabel("Age")
plt.ylabel("Salary")
# plt.show()

plt.figure(2)
plt.scatter(x_test,y_test,color = "blue")
plt.plot(x_train,x_p, color="red")
plt.title("Age vs Experience")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.show()
