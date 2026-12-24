import pandas as pd

# Pandas Objects
#
# Series → 1D (like a NumPy array + labels).
#
# DataFrame → 2D (like an Excel/SQL table).

# a=pd.Series([1,2,3,4,5])
# print(a)
 
data={'Name':['syed','Raj','max'],
      'Age':[25,20,33],
      'sex':['Male','Female','Male']}

df=pd.DataFrame(data)
# print(df)

# print(df.head())      # first 5 rows
# print(df.tail())      # last 5 rows
# print(df.shape)       # (rows, cols)
# print(df.columns)     # column names
# print(df.info())      # dtypes + null info
# print(df.describe())  # summary stats (only numeric cols)

# Selecting columns
# print(df['Name'])
# print(df[['Name','Age']])

# Selecting Rows
#
# iloc → index based (row/col numbers)
#
# loc → label based (row/col names)
# print(df.iloc[0:2])
# print(df.iloc[0])


# print(df.loc[0,'Name'])
# print(df.loc[:,['Name','Age']])

# Filtering Rows

# print(df[df['Age']>=25])
#
# print(df[(df['Age']>=25) & (df['sex']=='Male')  ])
#
#
# print(df.sort_values("Age", ascending=False))


# Create your own DataFrame for 5 employees with columns: Name, Age, Salary, Dept.
data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [25, 30, 35, 40],
    "Salary": [50000, 60000, 75000, 80000]
}
# dh=pd.DataFrame(data)
# print(dh)
# # Show:
#
# # First 3 rows
# print(dh.head())
# # Last 2 rows
# print(dh.tail())
# # Shape and column names
# print(dh.shape)
# # Summary stats for Salary
# print(dh.sum())
# # Select only Name & Salary.
# print(dh[['Name','Salary']])
# # Filter employees with Age > 30 and Salary ≥ 60000.
# print(dh[(dh['Age'] > 30) & (dh['Salary'] >= 60000)])
#
# # Sort employees by Salary descending.
# print(dh.sort_values('Salary',ascending=False))

new_data={"Name":["Syed","Ram","Cena","yash","Remo"],
          "Age":[10,8,12,5,15],"Marks":[80,35,29,99,40],
          "Class":["C","A","C","B","A"]}
new=pd.DataFrame(new_data)
print(new)

# Q2. Show the first 2 rows and the last 2 rows of the DataFrame.

print(new.head(2))
print(new.tail(2))

# Q3. Print the shape (rows × cols) and the column names.
print(new.shape)

# Q4. Get summary stats (describe) for the Marks column.
print(new['Marks'].describe())

# Q5. Select only the columns Name and Marks.

print(new[['Name','Marks']])

# Q6. Select the third row (use .iloc).

print(new.iloc[2:3])

# Q7. Select the Name of the first student (use .loc).

print(new.loc[0,'Name'])

# Q8. Filter students where:

print(new[(new['Age'] > 18) & (new['Marks'] >= 70)])

# Filter students whose Name is either "Ali" or "David"

print(new['Name'].isin(['Ali','David']))

# Q10. Sort students by Marks in descending order.
print(new.sort_values('Marks',ascending=False))
