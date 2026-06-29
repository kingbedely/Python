# Python program that prompts each of the ten students to input name 
#and marks obtained in 3 different subjects, compute the average of the marks and then gets a 
#grade as per the following rules:

#Average      Grade 
# 81-100   -   A
# 71-80    -   B
# 61-70    -   C
# 51-60    -   D
# 41-50    -   E
# Below 40 -   F 
#The output should include each student’s name and his/her grade. 

#ENTER LOOP
student_count = 1
while student_count <= 10:
    print(student_count)
    
    # Prompt for student's name [1, 11]
    name = str(input("Enter student's full name: "))
    
    # Prompt for marks in 3 subjects and convert to float [1, 11, 12]
    while True:
        mark1 = float(input("Enter mark for subject 1: "))
        if mark1 < 0.00 or mark1 > 100.00:
            print("OUT OF RANGE VALUE!")
        else:
            break
    while True:    
        mark2 = float(input("Enter mark for subject 2: "))
        if mark2 < 0.00 or mark2 > 100.00:
            print("OUT OF RANGE VALUE!")
        else:
            break
    while True:    
        mark3 = float(input("Enter mark for subject 3: "))
        if mark3 < 0.00 or mark3 > 100.00:
            print("OUT OF RANGE VALUE!")
        else:
            break
    # Compute the average of the marks [1]
    average_marks = (mark1 + mark2 + mark3) / 3
    
    # Determine the grade based on the average marks [1, 13]
    grade = ""
    if 81 <= average_marks <= 100:
        print("Grade = A")
    elif 71 <= average_marks <= 80:
        print("Grade = B")
    elif 61 <= average_marks <= 70:
        print("Grade = C")
    elif 51 <= average_marks <= 60:
        print("Grade = D")
    elif 41 <= average_marks <= 50:
        print("Grade = E")
    else:
        print("Grade = F")
    
    student_count += 1 # Increment student_count to move to the next student