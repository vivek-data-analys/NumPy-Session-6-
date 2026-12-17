import numpy as np 

np.random.seed(42)

water_ki  = np.random.randint(8,41,size=(12,20)) 
flat_no = np.arange(101,121)
month_name = ["jan","feb","march","April","May","June","July","Aug","Sep","Oct","Nov","Dec"]


havy = water_ki > 35 
print("Total Havy Usage Readings:",np.sum(havy))

row , column = np.where(havy)

for i in range(len(row)):
    print(
        f"month Name: {month_name[row[i]]},"
        f"flat no: {flat_no[column[i]]},"
        f"Usage: {water_ki[row[i],column[i]]} kl"
    )

    capped_ki = np.where(water_ki > 35,35,water_ki)

    print("Capped water usage:")
    print(capped_ki)

    print()