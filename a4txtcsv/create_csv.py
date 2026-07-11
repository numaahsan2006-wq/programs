import pandas as pd
from filedata import listofdata
# print(listofdata)
#create a dataframe
df = pd.DataFrame(listofdata)
print(df)
df.to_csv('try_csv.csv', index=False)
print("csv file created successfully")
import os
print(os.getcwd())