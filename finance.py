#INTEREST FOR CUTOMERS OF A MICROFINANCE BANK
#INITIALIZE COUNTER
counter = 1
while counter <= 1500:
    #GET INPUT
    P = float(input("Enter your principal amount \n"))
    R = float(input("Enter your rate \n"))
    T = float(input("Enter your time (in months) \n"))
    W = int(input("Enter the number of withdrawals "))

    interest = float(P * (T/12) * (R/100))
    A = P + interest

    #DECISION
    if (P >= 45000) and (W <= 3):
        print("Your comment =", A)
    else:
        print("Your answer =", P)
    counter += 1
    print ("End") # TO END THE PROGRAM
