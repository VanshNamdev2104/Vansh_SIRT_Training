import openpyxl
import pandas as pd
import matplotlib.pyplot as plt

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "student"

ws.append(['Name','Math','Science','English','Computer'])
ws.append(['Vansh',90,80,70,60])
ws.append(['Aditya',80,70,60,50])
ws.append(['Rohit',70,60,50,40])
ws.append(['Mohit',60,50,40,30])
ws.append(['Aarav',95,85,75,65])
ws.append(['Aman',87,78,68,58])
ws.append(['Himanshu',79,69,59,49])
ws.append(['Vipul',69,59,49,39])



wb.save("student.xlsx")
print("Excel file created successfully")
df = pd.read_excel("student.xlsx")
print(df)
df["Average"] = df[["Math","Science","English","Computer"]].mean(axis=1)
print(df[["Name","Average"]])

df["Result"] = df["Average"].apply(lambda x:"Pass"if x>=50 else "Fail")
print(df[["Name","Average","Result"]])

lowest = df.loc[df["Average"].idxmin()]
print(f"Lowest : {lowest["Name"]} - {lowest["Average"]}")
print(f"Class Average {df["Average"].mean():.2f}")

plt.figure(figsize = (10,6))
plt.bar(df["Name"],df["Average"],color="black")
plt.title("student avg marks")
plt.xlabel("students")
plt.ylabel("avg marks")
plt.axhline(y=60 , color = "red", linestyle="--",label="pass")

plt.legend()
plt.show()



