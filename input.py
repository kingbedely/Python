#WRITE A PYTHON PROGRAM TO COMPUTE THE VOLUME OF WATER A CYLINDRICAL OBJECT WITH RADIUS r AND HEIGHT h CAN HOLD

import math

#REQUEST USER'S INPUT

r = int (input("Enter the radius "))
h = int (input("Enter  the height "))

#Computation

vol = (math.pi*r*r*h)

print("The volume of water that the container can hold is: ",vol)