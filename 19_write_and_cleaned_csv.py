import csv

# # writing and cleaned csv file
# cleaned_row =[]
# with open("19_raw_sales_data.csv","r") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
    
#         row["Customer_Name"]= row["Customer_Name"].strip().title()
#         cleaned_row.append(row)
# # print(cleaned_row)
# with open("19_cleaned.csv","w",newline="") as f:
#     fieldnames = reader.fieldnames
#     writer = csv.DictWriter(f,fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(cleaned_row)

# with open("19_cleaned.csv","r") as f:
#     reader = csv.reader(f)
#     print(list(reader))


# cities = set()

# with open("19_raw_sales_data.csv","r",encoding="utf-8-sig") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         cities.add(row["City"].strip().title())

# print(cities)

# mapping = {
#     "Delhii":"Delhi",
#     "Paatna":"Patna",
#     "Pone":"Pune"
# }

# cleaned_row =[]
# with open("19_raw_sales_data.csv","r",encoding="utf-8-sig") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         city = row["City"].strip().title()
#         row["City"]=mapping.get(city,city)
#         cleaned_row.append(row)

# print(cleaned_row)

# with open("19_correctAndCleanData.csv","w") as f:
#     fieldnames = reader.fieldnames
    
#     writer = csv.DictWriter(f,fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(cleaned_row)


# with open("19_correctAndCleanData.csv","r") as f:
#     reader = csv.reader(f)
#     for row in reader:
#         print(row)

