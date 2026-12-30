## LIST

# create lists
fruits = ["Apple","Banana","Mango","Orange","Grapes"]

# print(fruits)

# print(fruits[0]," last element is ",fruits[len(fruits)-1])

# fruits.append("Guava")

# fruits.insert(2,"Python")
# fruits.remove("Mango")
numbers =[1,3,5,7,3,4,2,3]
# print(numbers)
# numbers.sort()
# print(numbers)
# numbers.sort(reverse=True)
# print(numbers)

# for fruit in fruits:
#     print(fruit)


# print(fruits)


# wrong=["Kolkatta","Bengluru"]
# fixed =[]
# print(wrong)
# for w in wrong:
#     w= w.replace("Kolkatta","Kolkata").replace("Bengluru","Bengaluru")
#     fixed.append(w)
# print(fixed)


# Extract years
codes=["Laptop-2024","Phone-2023"]
years =[]
print(codes)
print(years)
for c in codes:
    # years.append(c[c.find("-")+1:])
      years.append(c[-4:])
print(years)