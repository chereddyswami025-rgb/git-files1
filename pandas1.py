import numpy as np
import pandas as pd

data = {
    "Student_ID": [101,102,103,104,105,106,107,108,109,110,111,112,113,114,115],
    "Name": ["Arjun","Divya","Rahul","Sneha","Kiran","Anjali","Vikram","Pooja","Ravi","Meena","Suresh","Lavanya","Teja","Swathi","Nikhil"],
    "Gender": ["M","F","M","F","M","F","M","F","M","F","M","F","M","F","M"],
    "Branch": ["CSE","ECE","CSE","EEE","MECH","CSE","ECE","CSE","EEE","MECH","CSE","ECE","EEE","MECH","CSE"],
    "Year": [3,3,4,2,4,3,2,4,3,2,4,3,2,4,3],
    "CGPA": [8.5,9.1,7.8,8.0,6.9,9.3,7.2,8.8,7.5,6.8,8.9,7.9,7.0,8.1,9.0],
    "Maths": [85,92,78,80,69,95,72,88,75,68,90,79,70,82,91],
    "Physics": [82,90,75,76,65,93,70,85,73,66,88,77,68,80,89],
    "Programming": [90,94,85,70,60,98,75,92,72,65,95,80,67,78,96],
    "Attendance_Percentage": [92,95,88,85,75,96,80,93,82,78,94,86,79,90,97],
    "Internship_Completed": ["Yes","Yes","No","No","Yes","Yes","No","Yes","No","Yes","Yes","No","No","Yes","Yes"],
    "Placement_Status": ["Placed","Placed","Not Placed","Placed","Not Placed","Placed","Not Placed","Placed","Not Placed","Not Placed","Placed","Not Placed","Not Placed","Placed","Placed"],
    "Package_LPA": [6.5,8.0,0,5.5,0,9.2,0,7.5,0,0,8.8,0,0,6.0,9.5]
}

df1=pd.DataFrame(data)
# print(df1)

# print(df1.head(6))
# print(df1.columns)

# print(df1.iloc[2])
# print(df1['Name'])

# df1['n_col']='def_val'
# print(df1)

df1.at[5,'Name']='mahesh'
# print(df1.iloc[5])

# print(df1.loc[6,['Name','Programming','Attendance_Percentage']])
# print(df1[df1['Year']==2])

# print(df1[(df1['Year']==2)&(df1['Attendance_Percentage']>=80)])

# print(df1['Attendance_Percentage'].mean())

#rename used to change column names
df1.rename(columns={'Attendance_Percentage':'attend_perc'},inplace=True)
# print(df1)

c=df1.isnull().sum()
# print(c)


df1.loc['15','Name']=np.nan
 
# print(df1.isnull().sum())
# print(df1)
df1.dropna(inplace=True)
# print(df1)

m=df1['Physics'].sum() 
# print(m)

#round is used to get only two values after point
# print(df1['CGPA'].mean().round(2))

a=df1['Programming'].aggregate(['sum','mean'])
# print(a)
# print(df1)

#replace is used for changing values
df1['Branch'].replace({'CSE':'AIML'},inplace=True)
# print(df1)

df1['comp_name']='def_val'
# print(df1)

df1.loc[5,'comp_name']='wipro'
 
# print(df1)

# print(df1.iloc[3:8,2:7])


#converting into csv
c=df1.to_csv()
# print(c)

# print(df1['CGPA'].dtype)

#to know the datatypes of all columns
# print(df1.dtypes)

# print(df1['Programming'].sort_values())
# print(df1['Programming'].sort_index())

# df1['CGPA']=df1['CGPA'].astype(int)
# print(df1["CGPA"].dtype)
# print(df1.duplicated())
df2=df1[df1['Branch'].duplicated()]
# print(df2)
# print(df1)


# #for selecting multiple columns we add '[[]]' double brackets
# cus_df=df1[['CGPA','attend_perc']]

# print(cus_df)
# print(cus_df.corr())


# df1.drop('comp_name',axis=1,inplace=True)
# print(df1)

'''
value_counts() is used to:
📊 Count the frequency of unique values in a column.
'''
y=df1['Year'].value_counts()
print(y)


#for excel conversion you have to install  'openpyxl'
'''
✅ How To Open Excel File Correctly

You must open it using:

Microsoft Excel

WPS Office

LibreOffice

Google Sheets

OR

Right click → Open With → Excel


'''

# # print(df1.to_excel("output.xlsx"))

# print(df1.shape)

# print(df1)
# df1['Maths']=df1['Maths'].apply(lambda x:x+2)

# print(df1)

'''
Moving downwards → column-wise → axis=0
Moving sideways → row-wise → axis=1
'''

# df1['Total']=df1.apply(lambda row:row['Maths']+row['Physics'],axis=1)
# print(df1)

# print(df1["Maths"])
# #applymap() is used to apply a function to every single element of a DataFrame.

# df3=df1[['Maths','Physics','Programming']]

# df3=df3.applymap(lambda x:x*x)

# print(df3)


df1["Admission_Date"] = [
    "2023-06-22","2023-06-01","2022-06-11","2024-06-01","2022-06-01",
    "2023-06-08","2024-06-09","2022-06-01","2023-06-15","2024-06-01",
    "2022-06-01","2023-06-07","2024-06-10","2022-06-01","2023-06-12"
]

# print(df1)

# date=pd.to_datetime(df1["Admission_Date"])
# print(date)


# #extracting year from date
# print(date.dt.year)

# #extracting day from date
# print(date.dt.day)

# toppers=df1.groupby('CGPA').count()


# print(toppers)

'''
Note:if you doesnt perform any calculation(like count,sum) on groupby it gives output in the objective form
'''

'''
If you don’t add any aggregation function, groupby() will return a GroupBy object, not a normal DataFrame.

'''

mat_top=df1.groupby('Branch').agg(
    high_marks=('Maths',lambda x:(x>90).sum())
)

#displays those who got maths marks>85 in by distinct branches
print(mat_top)
# print(df1)
# print(df1.shape)

'''
Note:count checks every row and adds even the con is satisfied or not so it shows wrong
but condition sum only adds satisfied rows
'''


#filtering aiml branch
filter=df1[df1['Branch']=='AIML']
print(filter)


