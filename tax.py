deduct =10000
depend = 3000
income = int(input("Enter the income:"))
no_of_dep = int(input("Enter no of dep:"))

taxable = income - (deduct + (depend*no_of_dep))
tax = taxable*0.2

print("Tax is "+ str(tax))
