## CREATE A PYTHON PROGRAM TO GENERATE AN EMPLOYEE SALARY SLIP

#1. Write a python program that asks the user to enter :
# Employee Name 
# Basic Salary
# Bonus Amount
# Tax Percentage

# Your program should calculate :
# Gross Salary = Basic + Bonus
# Tax Amount = (Gross Salary * Tax%)/100
# Net Salary = Gross Salary - Tax Amount
# Finally. print a clean and clear Salary Slip showing all the values.

employeeName = input("Enter Your Name : ")
basicSalary = float(input("Enter your basic salary : "))
bonusAmount = float(input("Enter your bonus : "))
taxPercentage = float(input("Enter your tax percentage : "))

grossSalary = basicSalary + bonusAmount
taxAmount = (grossSalary*taxPercentage)/100
netSalary = grossSalary-taxAmount

print("\n==============================")
print("     EMPLOYEE SALARY SLIP     ")
print("==============================")
print("Name : ",employeeName)
print("Basic Salary : ",basicSalary)
print("Bonus Amount : ",bonusAmount)
print("Tax Percentage : ",taxPercentage)
print("------------------------------")
print ("Gross Salary : ",grossSalary)
print("Tax Amount : ",taxAmount)
print("Net Salary : ",netSalary)
print("------------------------------")

