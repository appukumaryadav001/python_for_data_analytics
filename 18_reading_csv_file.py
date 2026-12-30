import csv

# Read entire CSV
# with open ("18_retail_sales_practice.csv") as f:
#     reader = csv.reader(f)
#     print(list(reader))
#     # for row in reader:
#     #     print(row)

# # Read with DictReader
# with open("18_retail_sales_practice.csv","r",encoding="utf-8-sig") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         print(row["Order_ID"],row["Order_Date"],row["Customer_Name"])

## Total Sales
# total =0
# with open("18_retail_sales_practice.csv","r") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         total+=(int(row["Quantity"]) * int(row["Unit_Price_INR"]))
# print(total)

## Filter by city
# mumbai = []
# with open("18_retail_sales_practice.csv","r") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         if row["City"]=="Mumbai":
#            mumbai.append(row)

# print(mumbai)
