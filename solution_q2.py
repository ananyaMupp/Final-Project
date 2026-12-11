import pandas as pd
from sklearn.model_selection import train_test_split

#Dataset is split into training and testing data with 70% of the data to train the model
data = pd.read_csv("Naive-Bayes-Classification-Data.csv")
train_data, test_data = train_test_split(data, test_size=0.30, random_state=42, stratify=data["diabetes"])


#2.1.1 : Calculate P(y) 

P_Y = {
    #Go through the training data of P(Y) by finding all the rows where Y=1 and divinf by total rows
    1: float((train_data["diabetes"] == 1).sum()) / len(train_data),
    0: 1 - float((train_data["diabetes"] == 1).sum()) / len(train_data)



}

#2.1.2 : Calculate P(X1|Y), which is = P(X1Y)/P(Y)

P_X1_Given_Y = {} 

for Y in [1,0]:
    #Only unique values of X1 count so no repeats 
    for X1 in data["glucose"].unique():
        #Where both X1 and Y are true divide by P(Y) which we calculated earlier  
        prob = ((train_data["glucose"]==X1) & (train_data["diabetes"] == Y)).sum() / (P_Y[Y] * len(train_data))

        P_X1_Given_Y[(X1,Y)] = prob 



#2.1.3 Calculate P(X2|Y), which is = P(X2Y)/P(Y)

P_X2_Given_Y = {} 

for Y in [1,0]:
    for X2 in data["bloodpressure"].unique():
        #Where both X2 and Y are true divide by P(Y) which we calculated earlier  
        prob = ((train_data["bloodpressure"]==X2) & (train_data["diabetes"] == Y)).sum() / (P_Y[Y] * len(train_data))

        P_X2_Given_Y[(X2,Y)] = prob 

#2.2.1 Calculate P(Y| X1, X2), we can do this by P(X1,X2|Y) = P(X1|Y) *  P(X2|Y)
# P(Y|X1,X2) = P(Y)P(X1|Y)P(X2|Y) / Summation of y P(y)P(X1|Y)P(X2|y)

def inference (X1, X2):

    #When Y=1
    prob1= ( P_Y[1]*P_X1_Given_Y[X1,1]*P_X2_Given_Y[X2,1])

    #When Y=0
    prob0= ( P_Y[0]*P_X1_Given_Y[X1,0]*P_X2_Given_Y[X2,0])

    #Normalize so when added = 1, so add both to get denominator and divide each by the total
    total = prob1 + prob0
    if total == 0:
        return {1: P_Y[1], 0: P_Y[0]}

    prob1 = prob1/total
    prob0 = prob0/total

    return { 1: prob1 , 0: prob0}

#2.2.2 
#Lookup table for all the values of X1 and X2 in the test data
#Store the results of the inference function
lookup_table = {}
for X1, X2 in test_data[["glucose", "bloodpressure"]].values:
    lookup_table[(X1, X2)] = inference(X1, X2)


#2.3.1 : predictions
#The predictions are based on the lookup table
predictions_list = []
for X1, X2 in test_data[["glucose", "bloodpressure"]].values:

    p1= lookup_table[X1,X2][1]
    p0= lookup_table[X1,X2][0]

    if p1 > p0:
        prediction = 1
    else:
        prediction = 0
    predictions_list.append(prediction)

# 2.3.2 compute the number of correct predictions 
correct_predictions= 0
i = 0

#Compare each prediction with its actual value
for X1, X2, Y in test_data[["glucose", "bloodpressure", "diabetes"]].values:
    actualY= Y
    predictedY = predictions_list[i]

    if predictedY == actualY:
        correct_predictions+=1

    i+=1

#Calculated the percentage of correct predictions
accuracy =  correct_predictions / len(test_data)

print("The prior probabilities P(Y):", P_Y)
print("Number of correct predictions:", correct_predictions)
print("Total number of predictions:", len(test_data))
print("Accuracy:", accuracy)
