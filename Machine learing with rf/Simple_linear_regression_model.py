import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

d = {'Index' : [0,1,2,3,4,5,6,7,8,9],'country':["France","Spain","Germany","Spain","Germany","France","Spain","France","Germany","France"],"Age": [44,27,30,38,40,35,np.nan,48,50,37],"Salary": [72000,48000,54000,61000,np.nan,58000,52000,79000,83000,67000],"Purchased": ["No","Yes","No","No","Yes","Yes","No","Yes","No","Yes"]}

df = pd.DataFrame(data=d)

# print(df)

# Clean data by removing nan values 
df = df.fillna(df["Age"].mean())
df = df.fillna(df["Salary"].mean())
df.dropna(inplace = True)
# print(df)

#  linear regression based on age and salary

x = df.iloc[:,2].values
y = df.iloc[:,3].values


# print(x ,"\n",y)

from sklearn.model_selection import train_test_split

x_train , x_test , y_train , y_test = train_test_split(x,y,test_size=1/3,random_state=0)

# reshaping for sklearn

x_train = x_train.reshape(-1,1)
x_test = x_test.reshape(-1,1)
y_train = y_train.reshape(-1,1)
y_test = y_test.reshape(-1,1)

# print(x_train)
# print("hello world")
# print(y_train)
# print("hello world")
# print(x_test)
# print("hello world")
# print(y_test)
# print("hello world")


# fitting the simple linear regression model

from sklearn.linear_model import LinearRegression

re = LinearRegression()

re.fit(x_train,y_train)


# test prediiction

y_p = re.predict(x_test)
x_p = re.predict(x_train)

#  plot graph for visuialization

# print(x_test,y_test)
# print(x_train)
# print(x_p)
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

