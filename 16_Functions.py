## Functions
# def print1to5():
#     for i in range(1,6):
#         print(i)

# print1to5()

def welcome(name):
    print("Hello ",name)
    return name

# print(welcome("Appu"))

def clean_text(value):
    return value.strip().title()

# print(clean_text("  ApPU "))

# def fix_city(city):
#     city = city.lower().strip()
#     city = city.replace("mombai","mumbai")
#     city = city.replace("kolkatta","kolkata")
#     return city.title()

# def getYear(code):
#     return code[-4:]
# print(getYear("Laptop-2026"))


# def isValidEmail(email):
#     return "@" in email and "." in email
# print(isValidEmail("appu@gmailcom"))

# def totalSalary(basic,bonus):
#     return basic + bonus
# print(totalSalary(20000,5000))
# def stats(nums):
#     return min(nums),max(nums),sum(nums)/len(nums)
# print(stats([12,45,32,53,22]))


# def cleanList(values):
#     cleaned=[]
#     for v in values:
#         cleaned.append(v.strip().title())
#     return cleaned

# print(cleanList(["appu "," yADav","APPU"]))



## String functions
text = "banana"
# print(text.count("a"))

# print("hello.py".endswith(".py"))

# print("123".isdigit())

# print("ABC".isalpha())

# print("34ddf".isalnum())

## LIST functions
nums = [5,3,2,2,7]
nums.sort()
# print(nums)

# fruits = ["Banana","apple","Mango"]
# print(sorted(fruits))

marks = [20,10,30]
# print(min(marks),max(marks),sum(marks)/len(marks),sum(marks))

mylist = [1,2,1,3,1]
# print(mylist.count(1))

# print(mylist.index(2))

a = [1,2]
b=[3,4]
a.extend(b)
# print(a)
# print(b)

## NUMBER functions

# print(round(3.33,0))
# print(abs(-3))
# 
# print(pow(2,3))
# print(divmod(10,3))

# print(sum([5,5,5],5))

## Practical examples

products = [" mobile ","Laptop"," TABLET"]
clean = [p.strip().title() for p in products]
# print(clean)

emails =["appu@gmail.com","sneha@yehoo.com"]
# domains = [mail[mail.find("@")+1:]for mail in emails]




domain = [d[d.find("@")+1:] for d in emails]
# print(domain)

mobiles = ["9199038124","9292837382","98364478374","9142428405","83638743"]
# valid = [m for m in mobiles if m.isdigit() and len(m)==10]
# print(valid)
# validMob =[]
# for m in mobiles:
#     if(len(m)==10) and m.isdigit():
#         validMob.append(m)

# print(validMob)


