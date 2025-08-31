import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("House Price Prediction Dataset.csv")

df.dropna(inplace=True)
# print(df)

# x = df.iloc[:,1].values
# y = df.iloc[:,9].values

x = df.iloc[:,1].values
y = df.iloc[:,9].values

x = df[['Area', 'Floors']]

from sklearn.model_selection import train_test_split

x_train , x_test , y_train , y_test = train_test_split(x,y,test_size=0.3,random_state=0)

# reshaping for sklearn

x_train = x_train.reshape(-1,1)
x_test = x_test.reshape(-1,1)
y_train = y_train.reshape(-1,1)
y_test = y_test.reshape(-1,1)

from sklearn.linear_model import LinearRegression

re = LinearRegression()

re.fit(x_train,y_train)


# test prediiction

y_p = re.predict(x_test)
x_p = re.predict(x_train)


#  Errors

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

# Example evaluation
mae = mean_absolute_error(y_test, y_p)
mse = mean_squared_error(y_test, y_p)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_p)

print("Mean Absolute Error (MAE):", mae)
print("Mean Squared Error (MSE):", mse)
print("Root Mean Squared Error (RMSE):", rmse)
print("R² Score:", r2)






#  plot graph for visuialization

# print(x_test,y_test)
# print(x_train)
# print(x_p)
plt.figure(1)
plt.scatter(x_train,y_train,color = "green")
plt.plot(x_train,x_p, color="red")
plt.title("Area vs Price")
plt.xlabel("Area")
plt.ylabel("Price")
# plt.show()

plt.figure(2)
plt.scatter(x_test,y_test,color = "blue")
plt.plot(x_train,x_p, color="pink")
plt.title("Area vs Price")
plt.xlabel("Area")
plt.ylabel("Price")
plt.show()

