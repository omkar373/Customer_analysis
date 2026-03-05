from cProfile import label
from statistics import median

import pandas as pd
from numpy.ma.core import shape
from pandas import isnull

df = pd.read_csv('customer_shopping_behavior (1).csv')
print(df.head())

print(df.describe())

#replace null values

print(df.isnull().sum())

df['Review Rating']=df.groupby('Category')['Review Rating'].transform(lambda x:x.fillna(x.median()))

print(df.isnull().sum())

# changing column name

df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ",("_"))
df =df.rename(columns={'purchase_amount_(usd)':"purchase_amount"})

print(df.columns)

labels =["young adults","adults","mid aged",'senior']
df["age_group"]=pd.qcut(df['age'],q=4,labels=labels)

print(df[['age',"age_group"]].head())


print(df.isnull().sum())

# delete the column
print(df["discount_applied"]==df["promo_code_used"].all())

df=df.drop("promo_code_used",axis=1)
print(df.columns)

df.to_csv("new_customer_shopping_behavior.csv")