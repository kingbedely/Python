#NAME: OKECHUKWU BEDE-MANUEL OKECHUKWU
#MATRIC NUMBER: AU202300920
#COURSE: SOFTWARE ENGINEERING

#A PYTHON PROGRAM TO COMPUTE THE COMPOUND INTEREST FOR EVERY BANK CUSTOMER WHO INVESTS IN
#PRINCIPAL P, AT AN ANNUAL INTEREST RATE (in %), COMPOUNDED QUARTERLY, FOR A CERTAIN NUMBER OF YEARS

#A = Final amount (principal + interest) 
#P = Principal amount (initial investment) 
#r = Annual interest rate (decimal) 
#n = Number of times interest is compounded per year 
#t = Number of years the money is compounded per year 
#Compound Interest = Amount - Principal

#GET USER INPUT

P = float(input("Enter the principal amount (initial investment (N)): "))
r1 = float(input("Enter annual interest rate (%): "))
t = float(input("Enter the time in years: "))

#CONVERT RATE TO DECIMAL
r = r1 / 100

#QUARTERLY COMPOUNDING
n = 4

#CALCULATE FINAL AMOUNT
A = float(P * (1 + r/n) **(n*t))

#CALCULATE COMPOUND INTEREST
CI = float(A - P)

#PRINT RESULTS
print("Compound Interest: N", round(CI,2))