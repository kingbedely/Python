#A bank gives its 1589 customers monthly interest based on simple interest on principal P and 
#rate R (in percentage). Any customer is entitled to monthly interest provided he/she has a 
#minimum balance of N45,000 and not exceeding three withdrawal in a month. Write a Python 
#program to perform the task using while loop. Note: interest = p*(t/12)*r

#ENTER LOOP
customer_count = 1
while customer_count <= 1589:
    print(customer_count)

    #GET INPUT
    p = float(input("Enter your principal amount:\n"))
    r = float(input("Enter your rate (in percentage):\n"))
    t = float(input("Enter the time (in year):\n"))
    W  = int(input("Enter the number of withdrawals in a month: \n"))

    #COMPUTE INTEREST
    interest = p*(t/12)*r
    balance = p + interest

    #DECISION MAKING
    if (p >= 45000) and (W <= 3):
        print(balance)
    else:
        print(p)
    customer_count += 1        
    print ("End Program")