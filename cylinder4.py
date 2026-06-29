#NAME: OKECHUKWU BEDE-MANUEL OKECHUKWU
#MATRIC NUMBER: AU202300920
#COURSE: SOFTWARE ENGINEERING

#Using cmath class, write a Python program that inputs from the user the radius and height of a cylinder 
#and then computes the total surface area (TSA) of cylinder, in cm cube (Note: TSA of a cylinder = 2∏r2 + 2∏rh)

import cmath
#GET USER INPUT
r = float(input("Enter the radius of the cylinder (in cm) \n"))
h = float(input("Enter the height of the cylinder (in cm) \n"))

#COMPUTE TOTAL SURFACE AREA
TSA = float((2 * cmath.pi * r ** 2) + (2 * cmath.pi * r *h))

#DISPLAY OUTPUT
print("Total Surface Area of the cylinder is %0.2f" %TSA,"cm³")