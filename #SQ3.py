#START OF QUESTION 3 ANSWERING
import pandas as pd

#open file
dataset = pd.read_csv('Rock_Slopes_Table-Rock_Slope_Data.csv')
High_Risk = dataset[(dataset["Risk"] == "High")]

Medium_Risk = dataset[(dataset["Risk"] == "Medium")]

Low_Risk = dataset[(dataset["Risk"] == "Low")]

print(dataset)
#select the columns using pd (Clast Type, Clast Size, High Risk Slopes)

#Use the max function to