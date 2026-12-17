import numpy as np 

np.random.seed(42)

water_ki  = np.random.randint(8,41,size=(12,20)) 
flat_no = np.arange(101,121)
month_name = ["jan","feb","march","April","May","June","July","Aug","Sep","Oct","Nov","Dec"]


print("March Reading of Flat 120:",water_ki[-1,-1])

print("April Water Readings:",water_ki[0, :])

print("Full Year Readings of flat 105:",water_ki[:,4])

