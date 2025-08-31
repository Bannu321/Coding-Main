import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score,classification_report
from sklearn.neighbors import KNeighborsClassifier


# Load and preprocess data
df = pd.read_csv("distance base.csv")

# Strip white space
df = df.applymap(lambda x:x.strip() if isinstance(x, str) else x)

# Encode categorical cloumns: Color and size
label_encoders = {}
for column in ['Color','Size']:
    le = LabelEncoder()
    df[column] = le.fit_transform(df[column])
    label_encoders[column] = le

# Seperatet feautures and target
x = df[['Color', 'Size','Weight']]
y = df['Label']

le_label = LabelEncoder()

y = le_label.fit_transform(y)

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.1, random_state=42)

# Train the data

kn = KNeighborsClassifier(n_neighbors=3)
kn.fit(x_train, y_train)

# make prediction
y_p = kn.predict(x_test)

# Accuracy
print("Accuracy:", accuracy_score(y_test, y_p))

# Classification Report
print("Classification Report:")
print(classification_report(y_test, y_p))

decoded_predictions = le_label.inverse_transform(y_p)
print("Predicted labels:", decoded_predictions)


# # Visuailising

x_min , x_max  = x['Color'].min() - 1, x['Color'].max() + 1
y_min , y_max  = x['Weight'].min() - 1, x['Weight'].max() + 1
xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.05),np.arange(y_min, y_max, 1))

g_p = np.c_[xx.ravel(), yy.ravel()]


x_1 = df[['Color', 'Weight']]


x_1_train, x_1_test, y_train, y_test = train_test_split(x_1, y, test_size=0.1, random_state=42)

# Train the data

kn_1 = KNeighborsClassifier(n_neighbors=3)
kn_1.fit(x_1_train, y_train)



z = kn_1.predict(g_p)
z = z.reshape(xx.shape)

plt.figure(figsize=(8,6))
plt.contourf(xx, yy, z, alpha = 0.4, cmap = plt.cm.coolwarm)

for label in np.unique(y):
    idx = y = label
    plt.scatter(x.loc[idx, "Color"], x.loc[idx , "Weight"], label = le_label.inverse_transform([label])[0], edgecolors='k')

plt.xlabel('Color (enccoded)')
plt.ylabel("Weight (grams)")
plt.title("KNN Decision Boundary (Clor vs Weight)")
plt.legend()
plt.grid(True)
plt.show()
