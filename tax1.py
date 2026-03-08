income=int(input("Enter income: "))
tax=0
if(income <= 250000):
    tax=0
elif(income <= 500000):
    tax=0.05*(income-250000)
elif(income<=1000000):
    tax=12500 + (0.1*(income-500000))
elif(income>1000000):
    tax=62500+(0.2*((income)-1000000))

print(str(tax))
