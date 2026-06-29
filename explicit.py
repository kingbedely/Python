num_integer= 23
num_string= '12'

print ("Data type of num_string before Type Casting:",type(num_string))

num_string = float(num_string)

print ("Data Type of num_string after Type Casting:",type(num_string))

num_sum = num_string + num_integer
print ("Sum:",num_sum)
print ("Data Type of num_sum:",type(num_sum))