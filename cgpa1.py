#NAME: OKECHUKWU BEDE-MANUEL OKECHUKWU
#MATRIC NUMBER: AU202300920
#COURSE: SOFTWARE ENGINEERING

#Using “for loop”, write a python program that prompts each of the 5 AUI students in a class to enter his/her full
#name and current CGPA and the program display the appropriate class of degree based on the following
#classifications: 
#4.50 - 5.00: First class 
#3.50 – 4.49: Upper Second Class 
#2.40 – 3.49: Lower Second Class 
#1.50 – 2.39: Third Class 
#0.00 – 1.49: Failed 
#Note: The program should display “Out of range value” for entering less than zero and above 5.0 

#ENTER LOOP
for a in range (1 , 6):
    #BODY OF LOOP
    #GET INPUT
    name = str(input("Enter your full name \n"))
    while True:
        cgpa = float(input("Enter your current CGPA \n"))
        if cgpa < 0.00 or cgpa > 5.00:
            print("OUT OF RANGE VALUE!")
        else:
            break

    #CGPA CLASSIFICATION
    if cgpa >= 4.50:
        print("First class")
    elif cgpa >= 3.50:
        print("Upper Second Class")
    elif cgpa >= 2.40:
        print("Lower Second Class")
    elif cgpa >= 1.50:
        print("Third Class")
    else:
        print("Failed")