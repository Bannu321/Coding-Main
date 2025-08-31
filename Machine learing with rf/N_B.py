import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.naive_bayes import MultinomialNB
from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import CountVectorizer


nw = fetch_20newsgroups(subset="all", remove=('header','footers','quotes'))

x = nw.data
y = nw.target

from sklearn.model_selection import train_test_split

x_train , x_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=42)

vec = CountVectorizer()
x_train_v = vec.fit_transform(x_train)
x_test_v = vec.transform(x_test)

nv = MultinomialNB()
nv.fit(x_train_v,y_train)

y_p = nv.predict(x_test_v)

print("Accuracy : ", accuracy_score(y_test,y_p))
print("Confution Matrix :\n", confusion_matrix(y_test,y_p))
print("Classifiaction report\n",classification_report(y_test,y_p))



