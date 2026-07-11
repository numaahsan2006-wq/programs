import pandas as pd
df = pd.read_csv("assignment2.csv")
# print(df)

#print first two rows in a file
# print(df.head(2))
# #print last 2 rows
# print(df.tail(2))
#to print columns
# print(df.columns)
#summation of columns
# df["sumofcolumn"] = df["patient_id"] + df["patient_age"]
# print(df["sumofcolumn"])
# #average of columns
# df["average"]=df["sumofcolumn"]/3
# print(df["average"])
#in the a dataset uf values are missing in the column it skipped calculating avg

#max aged patient this is itertaing over everything
# df["maxage"] = df["patient_age"].max()
# print(df["maxage"]) 
#to print properly
# max_age = df["patient_age"].max(numeric_only=True)
# print(max_age)
#what if i want the whole row of max age
#top 3 old patients 
# senior = df.nlargest(3,"patient_age")
# print(f'top 3 senior citiznes : {senior}')
# max_age = df.nlargest(1,"patient_age")
# print(max_age)

#grouping by cities
# print(df.groupby("patient_disabilities"))



grouped = df.groupby("patient_allergies")

for allergy , group in grouped:
    print(allergy)
    print(group)