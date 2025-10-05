import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error,r2_score
import matplotlib.pyplot as plt


def MarvellousHeadBrainLinear(Datapath):
    Line = "*"*45

    df = pd.read_csv(Datapath)
    
    print("first few records of dataset are :")
    print(Line)
    print(df.head())
    print(Line)

    print("Statistical information of the datasets  :")
    print(Line)
    print(df.describe())
    print(Line)

    x = df[['Head Size(cm^3)']]
    y = df [['Brain Weight(grams)']]

    print("Independent variables are : Head size")
    print("Dependent variables are : Brain weight")
    
    print("total records in dataset :",x.shape)

    x_train, x_test , y_train,y_test = train_test_split(x,y,test_size = 0.2,random_state =42)
    print("dimensions of training datasets :",x_train.shape)
    print("Dimension of testing datasets :",x_test.shape)

    model = LinearRegression()
    model.fit(x_train,y_train)

    y_pred = model.predict(x_test)

    meansquarederror = mean_squared_error(y_test,y_pred)
    rootmeansqurederror = np.sqrt( meansquarederror)
    r2 = r2_score(y_test,y_pred)


    print("Visual representation :")

    plt.figure(figsize = (8,5))
    plt.scatter(x_test,y_test,color='blue',label = 'Actual')
    plt.plot(x_test.values.flatten(),y_pred,color='red',linewidth = 2,label = 'RegressionLine')
    plt.xlabel("Head Size(cm^3)")
    plt.ylabel('Brain Weight(grams)')
    plt.title("Marvellous Head Brain Regression")
    plt.legend()
    plt.grid(True)
    plt.show()

    print("Result of case study")
    print("Slope of line (m):",model.coef_[0])
    print("Y intercept (c)",model.intercept_)
    print("Mean squared error is :", meansquarederror)
    print("Root squared error is :",  rootmeansqurederror)
    print("R square value is :",r2)


def main():
    MarvellousHeadBrainLinear("MarvellousHeadBrain.csv")
if __name__=="__main__":
    main()