import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def MarvellousPredictor():
   #Load the data
   X=[1,2,3,4,5]
   Y=[3,4,2,4,5]

   print("Values of independent variable:",X)
   print("Values of dependent variable:",Y)
   
   X_sum=0
   Y_sum=0

   for i in range(len(X)):
      X_sum=X_sum + X[i]
      Y_sum=Y_sum + Y[i]
   
   mean_x=X_sum / len(X)
   mean_y=Y_sum / len(Y)

   print("The mean of x is",mean_x)
   print("The mean of y is",mean_y)
   
def main():
   MarvellousPredictor()

if __name__=="__main__":
   main()