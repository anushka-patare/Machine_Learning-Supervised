import pandas as pd 

def main():
    dataset = pd.read_csv("iris.csv")
    print(dataset.head())

if __name__=="__main__":
    main()