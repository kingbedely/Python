#NAME: OKECHUKWU BEDE-MANUEL OKECHUKWU
#MATRIC NUMBER: AU202300920
#COURSE: SOFTWARE ENGINEERING

#In a small scale company, each of the 5 workers is expected to work for up to 40 hour per week. A worker is also
#eligible for overtime pay. If the worker worked 35 hours or less, the program calculates the wage as the product
#of the hours worked and the hourly rate. If the worker worked more than 35 hours, the program calculates the wage
#as the sum of the first 35 hours at the regular hourly rate, plus the remaining hours at 1.5 times the hourly
#rate. Write a Python program to implement the task.

#ENTER THE LOOP
for w in range (1 , 6):
    #GET INPUT
    while True:
        hours = float(input("Enter the number of hours worked: "))
        if hours > 40:
            print("INVALID INPUT: Hours must not exceed 40.")
        else:
            break  
    rate = float(input("Enter the hourly rate for the company: "))

    #CALCULATE WAGE
    if hours <= 35:
        wage = hours * rate
    else:
        normal_wage = 35 * rate
        overtime_pay = (hours - 35) * (rate * 1.5)
        wage = normal_wage + overtime_pay

    #DISPLAY OUTPUT
    print("THE WAGE FOR THIS WORKER IS %0.2f" %wage)