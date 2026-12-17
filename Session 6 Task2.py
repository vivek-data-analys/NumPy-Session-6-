import numpy as np 

np.random.seed(42)

water_ki  = np.random.randint(8,41,size=(12,20)) 
flat_no = np.arange(101,121)
month_name = ["jan","feb","march","April","May","June","July","Aug","Sep","Oct","Nov","Dec"]



monsoon = water_ki[3:7,:]

first_quarter = water_ki[0:3,0:10]

alternate_months = water_ki[::2,:]

reversed_flats = water_ki[:,::-1]

assert monsoon.shape == (4,20)
assert first_quarter.shape == (3,10)
assert alternate_months.shape == (6,20)
assert reversed_flats.shape == (12,20)

print("Monsoon shape:",monsoon.shape)
print("first Quarter shape:",first_quarter.shape)
print("alternate months shape:",alternate_months.shape)
print("reversed flats shape:",reversed_flats.shape)