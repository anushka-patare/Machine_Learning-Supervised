import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn import metrics
import seaborn as sns

def Marvellousadvertise(Datapath):
    df = pd.read_csv(Datapath)
    
    print("Dataset sample is:")
    print(df.head())

    print("Clean the dataset")

    df.drop(columns= ["Unnamed: 0"],inplace=True)

    print("Updated dataset is :")

    print(df.head())

    print("Missing values in eah columns :",df.isnull().sum())

    print("statistical summary :",df.describe())  #describe method is use for statistical data

    print("Correlation matrix")
    print(df.corr())
    
    plt.figure(figsize=(10,5))
    sns.heatmap(df.corr(),annot = True,cmap = 'coolwarm')
    plt.title("Marvellous correlation heatmap")
    plt.show()

    
    sns.pairplot(df)
    plt.suptitle("pairplot of  Features ",y = 1.02)
    plt.show()
    
def main():
    Marvellousadvertise("Advertising.csv")


if __name__=="__main__":
    main()


    