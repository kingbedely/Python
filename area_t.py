#WRITE A PYTHON PROGRAM TO COMPUTE THE AREA OF 4 TRIANGLES WHOSE SIDES ARE A, B, C IN CM SQUARE

#ENTER THE LOOP
for i in range (1 , 5):
    #BODY OF THE LOOP
    #GET INPUT
    a = int(input("Enter the side a of the triangle: \n"))
    b = float(input("Enter the side b of the triangle: \n"))
    c = float(input("Enter the side c of the triangle: \n"))
    
    #INPUT S
    s = float(a + b + c)/2
       
    #COMPUTE AREA
    area = (s*(s - a)*(s - b)*(s - c))**0.5
    #DISPLAY RESULT
    print("The area of the triangle is: %0.2f" %area,"cm²")