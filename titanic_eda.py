import pandas as pd
df = pd.read_csv("titanic.csv")
print(df.head())
#print(df.shape())
print(df.info())  #Step1 Datset information check
print(df.describe())  #step3 basic statistics

#Data cleaning
df.drop("Cabin" , axis = 1 , inplace = True)

df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Embarked"] = df["Embarked"].mode([0])

print(df["Age"].isnull().sum())
print(df["Embarked"].isnull().sum())
print(df.isnull().sum())  #step2 missing value check

# #step4 survival count graph
# import seaborn as sns
# import matplotlib.pyplot as plt 
# sns.countplot(x = "Survived" , data = df)
# plt.show()

# #Step 5 male vs female survival
# sns.countplot(x = "Sex" , hue = "Survived" , data = df)
# plt.show()