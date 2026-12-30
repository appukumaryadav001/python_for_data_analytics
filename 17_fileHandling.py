## File Handling
#1) Reading full file
# with open("17_sample.txt","r") as f:
#     print(f.read())




#2) Reading line by line
# with open("17_sample.txt","r") as f:
#     for line in f:
#         print(line.strip().title())

#3) writing (overwrite)

# with open("17_notes.txt","w") as f:
#     f.write("day 20 - file Handling\n")
#     f.write("Learning read and write . \n")

# with open("17_notes.txt","r") as f:
#         print(f.read())


## 4) Appending
# with open("17_notes.txt","a+") as f:
#     f.write("\nHey my name is appu kumar this is the appnedig file ..")
# print(f.read())    
# f.close()
# print(f.read())

## 5) Cleaning data in file
# cleaned=[]
# with open("17_sample.txt","r") as f:
#     for line in f:
#         cleaned.append(line.strip().title())
# with open("17_cleaned_output.txt","w+") as f:
#     for city in cleaned:
#         f.write(city+"\n")
#     f.seek(0)
#     cleaned_file =f.read()

# print(cleaned_file)

## 6) Counting lines
count =0
with open("17_sample.txt","r") as f:
    for _ in f:
        count+=1
print(count)
