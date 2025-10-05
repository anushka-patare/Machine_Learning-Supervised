# X: 1,2,3,6
# Y: 2,3,1,5

import numpy as np
import math

def EucDistance(P1,P2):
    Ans = math.sqrt((P1['x']-P2['x'])**2 +(P1['y']-P2['y'])**2)
    return Ans

def MarvellousKNN():
    line = "-"*50

    data = [{'point':'A','x':1,'y':2,'label':'Red'},
           {'point':'B','x':2,'y':3,'label':'Red'},
           {'point':'C','x':3,'y':1,'label':'Blue'},
           {'point':'D','x':6,'y':5,'label':'Blue'}]
    
    print(line)
    print("Training dataset :")
    print(line)
    
    for i in data:
        print(i)
    print(line)
    
    new_point={'x':3,'y':3}
    
    #calculate the distances
    for d in data:
        d['distance']=EucDistance(d,new_point)

    print(line)
    print("calculated distances are :")
    print(line)
    
    for d in data:
        print(d)

    #sort by distance

    sorted_data = sorted(data,key = lambda item : item['distance'])
    print("Sorted data is :")
    
    for d in sorted_data:
        print(d)

    k = 3
    nearest = sorted_data[:k]
    print(line)
    print("sorted 3 elements are:")

    for d in nearest:
        print(d)

    print(line)

    #Voting

    votes = {}
    for neighbours in nearest:
        label = neighbours['label']
        votes[label] = votes.get(label,0) + 1

    print(line)
    print("result of voting is :")
    print(line)

    for d in votes:
        print("names:",d, "Value :",votes[d])
    print(line)
    
    predicted_class = max(votes, key = votes.get)
    
    print("Predicted class for point 3,3 is:",predicted_class)

def main():
    print("Demonstration of KNN alogorithm")
    MarvellousKNN()

if __name__=="__main__":
    main()