import pandas as pd

# # Load CSV FILE
# df = pd.read_csv("21_Employee_Data.csv")
# # print("\n--- Row Data")
# # pd.set_option("display.max_columns",None)
# # print(df.head())
# # print(df)

# #Bottom 5 rows
# # print(df.tail())

# ## Basic fInformation
# # print("\nShape",df.shape)
# # print("\nRows",df.columns)
# # print("\nInfo",df.info())

# ## CLEAN TEXT DATA (VERY IMPORTANT)
# # clean Employee name
# df["Employee_Name"] = df["Employee_Name"].str.strip().str.title()
# # print(df)

# df['City']=df['City'].str.strip().str.title()
# # # pd.set_option("display.max_columns",None)
# # print(df.head().to_string())


# # #Clean departmant
# df["Department"]=df["Department"].str.strip().str.title()

# # print(df.to_string())

# ## Remove Duplicates
# print("\nDuplicate Remove",df.duplicated().sum())
# df = df.drop_duplicates()
# print(df.to_json())


df = pd.read_csv("21_Employee_Data.csv")

# print(df.head(10))
# print(df.tail(10))
# print(df.sample(7))
# print(df.to_string())
# print(df.info())
# print(df.describe())
# print(df.shape)
# print(df.columns)
# print(df.dtypes)
# print(df.index)


# print(df["Employee_Name"])
# print(df[["Employee_Name","Salary"]])


# print(df.loc[9])
# print(df.loc[0,"Employee_Name"])


# print(df.iloc[0:3])
# print(df.iloc[0:5,0:3])


# df["City"] = df["City"].str.strip()

# df["City"] = df["City"].replace("Pone","Pune")
# print(df)

# df = df.rename(columns={
#     "Employee_Name":"Name"
# })
# print(df)


# df = df.drop(columns=["Joining_Year"])
# print(df)


# df = df.drop(index=1)
# print(df)


# print(df.isnull())
# print(df.isnull().sum())

# print(df.notnull().sum())


# df = df.dropna()
# print(df)\



# print(df.duplicated())

## SORT_VLUES()

# df = df.drop_duplicates(subset=["Employee_ID"])
# df = df.sort_values(["Salary"],ascending=False)
# print(df)

# print(df.sort_values(["Department","Salary"],ascending=[True,False]))
# print(df.sort_values(["Salary"],ascending=False))


## SORT INDEX
# print(df.sort_index(ascending=False))

## FILTER 
# print(df[df["Salary"]>50000])
# print(df[df["Department"]=="IT"])
# print(df[df["Joining_Year"]==2020])

# print(df[(df["Salary"]>40000) | (df["Salary"]<60000)])

# print(df[df["Salary"].between(40000,60000)])

# print(df[(df["Department"]=="IT") & (df["Salary"]>=50000)])

# print(df[(df["Department"]=="IT")| (df["Department"]=="HR")])

# print(df[df["City"].isin(["Delhi","Pune","Patna"])])

# print(df.query("Salary > 50000"))

# print(df["Salary"].sum())
# print(df["Salary"].mean())
# print(df["Salary"].median())
# print(df["Salary"].mode())
# # print(df["Salary"].max())
# print(df["Salary"].min())
# print(df["Salary"].count())
# print(df["Salary"].std())
# print(df["Salary"].var()) 


## GROUPBY 
# print(df.groupby("Department")["Salary"].mean())

# print(df.groupby("Department")["Salary"].sum())
# print(df.groupby("Department")["Employee_ID"].count())

# print(df.groupby("Department")["Salary"].agg(["count","sum","mean","max","min"]))


## VALUE COUNTS AND UNIQUE VALUES

# print(df["City"].str.strip().str.title().value_counts())

# print(df["City"].str.strip().str.title().unique())

# print(df["City"].str.strip().str.title().nunique())

## NEW COLUMN ADD 

# df["Bonus"]= df["Salary"]*0.12
# print(df.head())

# df["Total_Income"]=df["Salary"] + df["Bonus"]

# print(df.to_string())

# df = df.assign(
#     Bonus=df["Salary"]*0.12
#     )
# print(df.to_string())


## Data Types Change Karna

# df["Salary"]= df["Salary"].astype(int)
# print(df.info())

# df["Employee_ID"] = df["Employee_ID".astype(str)]

# df["Salary"] = pd.to_numeric(df["Salary"],errors="coerce")
# print(df["Salary"])

# df["Joining_Year"] = pd.to_datetime(df["Joining_Year"])
# print(df.info())


## Data Combine 

df1 = pd.read_csv("21_employee_2025.csv")

df2 = pd.read_csv("21_employee_2026.csv")

# combined = pd.concat([df1,df2],ignore_index=True)
# print(combined.to_string())

df1=pd.read_csv("21_employee.csv")
df2 = pd.read_csv("21_department_details.csv")


# print(df1)
# print(df2)

# result = pd.merge(df1,df2,on="Department",
#                   how="inner")

# print(result.to_string())
# df1.to_excel("cleaned_employee.xlsx",index=False)

# avg_salary_dept = df.groupby("Department")["Salary"].mean()
# print(avg_salary_dept)
# df["City"] = df["City"].str.title().str.strip()
# df= df.drop_duplicates(subset=["Employee_ID"],keep="last")
# total_Salary_city = df.groupby("City")["Salary"].sum()

# print(total_Salary_city

# count_dept = df.groupby("Department")["Employee_ID"].count()

# print(count_dept)
# print(df.describe())

## sort by salary descending
# sortedSalary = df.sort_values(["Salary"],ascending=False)

# print(sortedSalary.to_string())

## usign isin()

# IT_and_Finance = df[df["Department"].isin(["IT","Finance"])]

# print(IT_and_Finance.to_string())

# salary_stats = df.groupby("Department")["Salary"].agg(["min","max","mean","count"])

# print(salary_stats.to_string())