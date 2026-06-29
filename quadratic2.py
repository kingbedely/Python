#NAME: OKECHUKWU BEDE-MANUEL OKECHUKWU
#MATRIC NUMBER: AU202300920
#COURSE: SOFTWARE ENGINEERING

#Write a Python program to find roots of three different quadratic equations of the form: ax2 + bx – c.

import math

#ENTER THE LOOP
for i in range(1, 4):
    #GET INPUT
    while True:
        a = float(input("Enter the co-efficient a (non-zero): "))
        if a == 0:
            print("Coefficient 'a' cannot be 0 for a quadratic equation.")
        else:
            break    
    b = float(input("Enter the co-efficient b: "))
    c = float(input("Enter the constant c: "))
    
    #CALCULATE DISCRIMINANT
    D = math.sqrt(b**2 - 4*a*(-c))

    #COMPUTE ROOT
    x1 = float((-b + D)/(2*a))
    x2 = float((-b - D)/(2*a))

    #DISPLAY OUTPUT
    print("The roots of the quadratic equation are %0.2f" %x1, "and %0.2f" %x2)