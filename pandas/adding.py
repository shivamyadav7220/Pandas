#adding columns
import pandas as pd
data={
    "Name":["ankit","aditi","shivam","pragati","singh","yadav","priya","shiva"],
    "Age":[21,20,20,20,50,60,89,99],
    "Salary":[50000,100000,1500000,20000,24000,30000,35000,40000],
    "Performance score":[23,45,56,67,78,98,79,94]
    
}

df =pd.DataFrame(data)
#square brakcets df["column_Name"] = same_Data
print(df)

df["Bonus"]=df['Salary']=0.1
print(df)

#using insert()
# df.insert(Loc,"Column_Name",same_data )
df.insert(0,"Employee ID",[10,20,30,40,50,60,70,80] )
print(df)
