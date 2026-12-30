## SETS
# create sets
fruits = {"Apple","Banana","Apple","Orange","Mango","Mango"}
# print(fruits)
# for fruit in fruits:
    # print(fruit)

fruits.add("Papaya")
# print(fruits)

fruits.discard("Papaya")
# print(fruits)

# a ={1,2,3}
# b ={3,4,5}
# print("a : ",a)
# print("b : ",b)
# print("Union a | b : ",a|b)
# print("Intersection : a & b ",a &b)
# print("Differece : a - b",a-b)
# print("Union b | a : ",b|a)
# print("Intersection : b & a ",b &a)
# print("Differece : b - a",b-a)

## Remove duplicates
cities = ["Mumbai","Pune","Delhi","Mumbai"]
unique = set(cities)
# print(unique)
# print(cities)

## Missing values
list1={"SQL","Excel","Power BI"}
list2 = {"SQL","Power BI"}

missing =list1 - list2
# print(missing)

## Common skills
deptA = {"SQL","Excel","Python"}
deptB ={"Excel","Python","Power BI"}

commonDeptC = deptA & deptB
# print(commonDeptC)

