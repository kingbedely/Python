#WRITE A PYTHON PROGRAM TO COMPUTE SIMPLE INTEREST (2 d.p) FOR 4 CUSTOMERS IN A FINANCIAL INSTITUTION
#I = PRT/100

#GET USER INPUT

P = float(input("Enter the deposit: \n"))
R = float(input("Enter the rate (in %): \n"))
T = float(input("Enter the time (in years): \n"))

#ENTER THE LOOP
c = 1
for c in range (c < 5):
    #BODY OF THE LOOP
    #COMPUTE INTEREST
    Interest = ((P*R*T)/100)
    #DISPLAY THE RESULT
    print("The interest on the deposit is: %0.2f" %Interest)