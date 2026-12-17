import numpy as np 

np.random.seed(42)

water_ki  = np.random.randint(8,41,size=(12,20)) 
flat_no = np.arange(101,121)
month_name = ["jan","feb","march","April","May","June","July","Aug","Sep","Oct","Nov","Dec"]


flat_possition = [2,9,14,19]

month_possition = [3,8,2]

audit_sample =  water_ki[month_possition][:,flat_possition]


print("Selected Months:",[month_name[i] for i in month_possition])
print("selected flats:",flat_no[flat_possition])

print("\nAudit sample")
print(audit_sample)

assert audit_sample.shape==(3,4)

print("\n shape:",audit_sample.shape)



