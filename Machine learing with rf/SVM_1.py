import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score,classification_report


d = pd.read_csv("distance base.csv")
df = pd.DataFrame(data = d)


le_color = LabelEncoder()
le_size = LabelEncoder()
le_label = LabelEncoder()

df["Color"] = le_color.fit_transform(df["Color"])     # Red, Green, etc.
df["Size"] = le_size.fit_transform(df["Size"])        # Small, Medium, Large
df["Label"] = le_label.fit_transform(df["Label"]) 


x = df[["Color","Size","Weight"]]
y = df["Label"]

from sklearn.model_selection import train_test_split

x_train , x_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=42)





