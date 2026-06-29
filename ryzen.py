print("Kendrick Lamar")

age="38"

print(f"you are {age} years old")

#Typecasting

name = "kingbedely"
age = 25
gpa = 5.0
is_student = True

print(type(name))
print(type(age))
print(type(gpa))
print(type(is_student))

gpa = int(gpa)
print(gpa)

age = str(age)

age += "1"

print(age)
print(type(age))

name = bool(name)

print(name)



# input() = A function that prompts the user to enter data
#           Returns the entered data as a string

input()

input("What is your name?:")

name = input("What is your name?: ")
age = int(input("How old are you?: "))

age = age + 1

print(f"Hello {name}!")
print("HAPPY BIRTHDAY!")
print(f"You are {age} years old")


#Exercise 
# Area of a rectangle

length = float(input("Enter Length... "))
width = float(input("Enter Width... "))
area = length * width

print(f"Area = {area}")


#Shopping cart program

