#series


import pandas as pd
# print(pd.__version__)

# series = a pandas 1d labeled array that can hold any data type 
#             think of it as single column in a spreadsheet (1d)

data = [100, 20, 250]
series = pd.Series(data, index = ['a', 'b', 'c'])
 
series.loc['a'] = 100 # changing the Value

a = series.iloc[0] # Getting the First value
a = series.iloc[1] # Getting the Second value
# print(series.iloc[3])  # prints value of 4th row 
# print(series.loc['a'])  # printing specific value, here of 'a'

print(series[series < 50])  # printing values with condition. 



#-----Creating series using Dictionaries-----
# 
colories = {"Day 1": 1340, "Day 2": 2340, "Day 3": 3400}

series = pd.Series(colories)

print(series)

print(series[series <= 2000])




