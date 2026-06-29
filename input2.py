#PYTHON PROGRAM TO COMPUTE VOLUME OF A CYLINDER

import math

#Input values

r = input("Enter the radius of the cylinder: ")
h = input("Enter the height of the cylinder: ")

volume = math.pi*float(r)**2*float(h)

print ("The volume of the cylinder is:",volume, "cm cube")

