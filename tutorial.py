"""
This is a comment
written in
more than just one line

"""

#Camel Case
#Each word, except the first, starts with a capital letter:
#myVariableName = "John"

#Pascal Case
#Each word starts with a capital letter:
#MyVariableName = "John"

#Snake Case
#Each word is separated by an underscore character:
#my_variable_name = "John"

#ASSIGNING MANY VARIABLES ON ONE LINE
x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)

#A VALUE TO MULTIPLE VARIABLES
a = b = c = "Orange"
print(a)
print(b)
print(c)

#Unpack a Collection
#If you have a collection of values in a list, tuple etc. 
#Python allows you to extract the values into variables. This is called unpacking.

#UNPACKING A LIST
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x) #TO OUTPUT VARIABLES, THE print() IS USED
print(y)
print(z)

#OUTPUT MULTIPLE VARIABLES
x = "Python"
y = "is"
z = "awesome"
print(x, y, z)

#ALSO
x = "Python "
y = "is "
z = "awesome"
print(x + y + z)

#GLOBAL VARIABLES
x = "awesome"

def myfunc():
  print("Python is " + x)

myfunc()

#If you create a variable with the same name inside a function, this variable will be local, and can only be used
#inside the function. The global variable with the same name will remain as it was, global and with the original
#value.
#EXAMPLE
x = "awesome"

def myfunc():
  x = "fantastic"
  print("Python is " + x)

myfunc()

print("Python is " + x)

#TO CREATE A GLOBAL VARIABLE INSIDE A FUNCTION,
def myfunc():
  global x
  x = "fantastic"

myfunc()

print("Python is " + x)

#TO CHANGE THE VALUE OF A GLOBAL VARIABLE, ALSO
x = "awesome"

def myfunc():
  global x
  x = "fantastic"

myfunc()

print("Python is " + x)

#DATA TYPES
#Text Type:	str
#Numeric Types:	int, float, complex
#Sequence Types:	list, tuple, range
#Mapping Type:	dict
#Set Types:	set, frozenset
#Boolean Type:	bool
#Binary Types:	bytes, bytearray, memoryview
#None Type:	NoneType

#TYPE CONVERSION
x = 1    # int
y = 2.8  # float
z = 1j   # complex

#convert from int to float:
a = float(x)

#convert from float to int:
b = int(y)

#convert from int to complex:
c = complex(x)

print(a)
print(b)
print(c)

print(type(a))
print(type(b))
print(type(c))

#Note: You cannot convert complex numbers into another number type.

#Python does not have a random() function to make a random number, but Python has a built-in module called
#random that can be used to make random numbers:
import random

print(random.randrange(1, 10))

#ASSIGNING MULTILINE STRINGS TO VARIABLES.....
a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a)

#FOR ACCESS TO ELEMENTS IN A STRING, THEIR POSITIONS ARE USED....
a = "Hello, World!"
print(a[1])

#Since strings are arrays, we can loop through the characters in a string, with a for loop.
for x in "banana":
  print(x)

#Check String
#To check if a certain phrase or character is present in a string, we can use the keyword in.
#Example: Check if "free" is present in the following text:
txt = "The best things in life are free!"
print("free" in txt)#Naturally returns boolean True or False

#Check if NOT
#To check if a certain phrase or character is NOT present in a string, we can use the keyword not in.
#Example: Check if "expensive" is NOT present in the following text:
txt = "The best things in life are free!"
print("expensive" not in txt)#Naturally returns boolean True or False

#Slicing
#You can return a range of characters by using the slice syntax.
#Specify the start index and the end index, separated by a colon, to return a part of the string.
b = "Hello, World!"
print(b[2:5])

#Slice From the Start
#By leaving out the start index, the range will start at the first character:
#Example: Get the characters from the start to position 5 (not included):
b = "Hello, World!"
print(b[:5])

#Slice To the End
#By leaving out the end index, the range will go to the end:
#Example: Get the characters from position 2, and all the way to the end:
b = "Hello, World!"
print(b[2:])

#Negative Indexing
#Use negative indexes to start the slice from the end of the string:
#Example: Get the characters:

#From: "o" in "World!" (position -5)
#To, but not included: "d" in "World!" (position -2):

b = "Hello, World!"
print(b[-5:-2])

#MODIFY STRINGS

#Uppercase
a = "Hello, World!"
print(a.upper())

#Lowercase
a = "Hello, World!"
print(a.lower())

#Remove Whitespace
#Whitespace is the space before and/or after the actual text, and very often you want to remove this space.
a = " Hello, World! " #The strip() method removes any whitespace from the beginning or the end:
print(a.strip()) #returns "Hello, World!"

#Replace string
a = "Hello, World!"
print(a.replace("H", "J"))

#Split string
#The split() method returns a list where the text between the specified separator becomes the list items.
#The split() method splits the string into substrings if it finds instances of the separator:
a = "Hello, World!"
print(a.split(",")) #returns ['Hello', ' World!']

#STRING CONCATENATION
#To concatenate, or combine, two strings you can use the + operator.
#Example: Merge variable a with variable b into variable c:
a = "Hello"
b = "World"
c = a + b
print(c)
#To add a space between them, add a " ":
a = "Hello"
b = "World"
c = a + " " + b
print(c)

#STRING FORMAT
"""
age = 36
txt = "My name is John, I am " + age
print(txt)
""" #This will produce an error:

#But we can combine strings and numbers by using f-strings or the format() method!
#F-Strings: was introduced in Python 3.6, and is now the preferred way of formatting strings. 
#To specify a string as an f-string, simply put an f in front of the string literal, and add curly brackets {} as 
#placeholders for variables and other operations. Example:
age = 36
txt = f"My name is John, I am {age}"
print(txt)

#Placeholders and Modifiers:
#A placeholder can contain variables, operations, functions, and modifiers to format the value.
#Example: Add a placeholder for the price variable:
price = 59
txt = f"The price is {price} dollars"
print(txt)

#A placeholder can include a modifier to format the value.
"""
A modifier is included by adding a colon : followed by a legal formatting type,
like .2f which means fixed point number with 2 decimals:
"""
#Example: Display the price with 2 decimals:
price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)
#A placeholder can contain Python code, like math operations:
#Example: Perform a math operation in the placeholder, and return the result:
txt = f"The price is {20 * 59} dollars"
print(txt)

#ESCAPE CHARACTERS:
"""
To insert characters that are illegal in a string, use an escape character.
An escape character is a backslash \ followed by the character you want to insert.
An example of an illegal character is a double quote inside a string that is surrounded by double quotes
"""
#To fix this problem, use the escape character \":
#Example: The escape character allows you to use double quotes when you normally would not be allowed:
txt = "We are the so-called \"Vikings\" from the north."

#Other escape characters
"""
Code	Result	
\'	Single Quote	
\\	Backslash	#This will insert one \ (backslash).
\n	New Line	
\r	Carriage Return
\t	Tab	
\b	Backspace	
\f	Form Feed	
\ooo	Octal value	
\xhh	Hex value
"""

#STRING METHODS
#  Method	                Description
"""
capitalize()  	Converts the first character to upper case
casefold()     	Converts string into lower case
center()	      Returns a centered string
count()	        Returns the number of times a specified value occurs in a string
encode()	      Returns an encoded version of the string
endswith()	    Returns true if the string ends with the specified value
expandtabs()	  Sets the tab size of the string
find()	        Searches the string for a specified value and returns the position of where it was found
format()	      Formats specified values in a string
format_map()	  Formats specified values in a string
index()	        Searches the string for a specified value and returns the position of where it was found
isalnum()	      Returns True if all characters in the string are alphanumeric
isalpha()	      Returns True if all characters in the string are in the alphabet
isascii()	      Returns True if all characters in the string are ascii characters
isdecimal()	    Returns True if all characters in the string are decimals
isdigit()	      Returns True if all characters in the string are digits
isidentifier()	Returns True if the string is an identifier
islower()	      Returns True if all characters in the string are lower case
isnumeric()	    Returns True if all characters in the string are numeric
isprintable()	  Returns True if all characters in the string are printable
isspace()	      Returns True if all characters in the string are whitespaces
istitle()	      Returns True if the string follows the rules of a title
isupper()	      Returns True if all characters in the string are upper case
join()	        Joins the elements of an iterable to the end of the string
ljust()	        Returns a left justified version of the string
lower()        	Converts a string into lower case
lstrip()       	Returns a left trim version of the string
maketrans()	    Returns a translation table to be used in translations
partition()	    Returns a tuple where the string is parted into three parts
replace()	      Returns a string where a specified value is replaced with a specified value
rfind()	        Searches the string for a specified value and returns the last position of where it was found
rindex()	      Searches the string for a specified value and returns the last position of where it was found
rjust()	        Returns a right justified version of the string
rpartition()  	Returns a tuple where the string is parted into three parts
rsplit()	      Splits the string at the specified separator, and returns a list
rstrip()	      Returns a right trim version of the string
split()	        Splits the string at the specified separator, and returns a list
splitlines()	  Splits the string at line breaks and returns a list
startswith()	  Returns true if the string starts with the specified value
strip()       	Returns a trimmed version of the string
swapcase()	    Swaps cases, lower case becomes upper case and vice versa
title()        	Converts the first character of each word to upper case
translate()    	Returns a translated string
upper()	        Converts a string into upper case
zfill()        	Fills the string with a specified number of 0 values at the beginning
"""

#Evaluate Values and Variables
#The bool() function allows you to evaluate any value, and give you True or False in return,

#Example: Evaluate a string and a number:
print(bool("Hello"))#True
print(bool(15))#True

#When Does bool() Return False?
#Python considers only a small set of values as falsy:
"""
.False

.None

.0 (int, float, complex zero → 0, 0.0, 0j)

.Empty sequences/collections ("", [], (), {}, set(), range(0))

.Custom objects that define a __bool__() or __len__() method returning False or 0.
"""
#Examples:
print(bool(""))      # False (empty string)
print(bool(0))       # False (zero)
print(bool([]))      # False (empty list)
print(bool(None))    # False
#Of course the value False evaluates to False, i.e.
bool(False)

#Evaluates to False, if you have an object that is made from a class 
#with a __len__ function that returns 0 or False;
class myclass():
  def __len__(self):
    return 0

myobj = myclass()
print(bool(myobj))
"""
   1. class myclass():

This defines a class named myclass.

A class is a blueprint for creating objects (instances).

Inside the class, you define methods (functions) and attributes (variables).

Even if you leave the parentheses empty (myclass: instead of myclass():), it works the same. The parentheses are used if you want to explicitly inherit from another class (e.g., class myclass(BaseClass):).

   2. def __len__(self):

def defines a method (a function that belongs to the class).

__len__ is a special method (also called a dunder method, short for “double underscore”).

Python looks for __len__ when you call len(obj) or when it needs to check truthiness (if no __bool__ is defined).

self is the first parameter of every instance method in a class.

It represents the actual object being used.

When you write myobj = myclass() and later call myobj.__len__(), Python automatically passes myobj as the value of self.

You don’t have to pass it manually: myobj.__len__() works like myclass.__len__(myobj).

Think of self as the handle that lets methods access the object’s data (its attributes).

   3. return 0

This makes the __len__ method always return 0.

It means: “This object has length 0 (empty).”

Because of this, len(myobj) will give 0.

And since Python uses __len__ to decide truthiness, bool(myobj) becomes False.

   4. myobj = myclass()

This creates an instance (object) of myclass.

myclass() calls the class’s constructor (__init__ if defined; if not, the default empty one is used).

The result is an object stored in the variable myobj.

Now myobj can access all methods and attributes of myclass.

   5. print(bool(myobj))

bool(obj) asks Python: “Is this object truthy or falsy?”

Python checks:

Does myobj have a __bool__ method? → No.

Does it have a __len__ method? → Yes → calls myobj.__len__().

myobj.__len__() returns 0.

0 means False in Python.

So bool(myobj) → False.

print(False) outputs:

False
"""

#Example with self in action

#To see self more clearly, let’s add an attribute:

class myclass:
    def __init__(self, items):
        self.items = items   # store items inside the object
    
    def __len__(self):
        return len(self.items)

# Create an object with 3 items
myobj = myclass([1, 2, 3])

print(len(myobj))   # 3  (calls __len__)
print(bool(myobj))  # True (non-zero length means truthy)

"""
Here, self.items is unique to each object you create.
If you create another object, it gets its own items.
self makes it possible for the method to access the data stored in that particular instance.
"""
   
"""In summary:"""

#class defines a blueprint.
#__len__ is a special method used for length/truthiness.
#self represents the instance being operated on.
#Returning 0 makes the object falsy (bool(myobj) == False).
#Without __len__ or __bool__, objects default to truthy.

#Functions can return a boolean
def myFunction() :
  return True

print(myFunction())

#You can execute code based on the Boolean answer of a function:
#Example: Print "YES!" if the function returns True, otherwise print "NO!":
def myFunction() :
  return True

if myFunction():
  print("YES!")
else:
  print("NO!")

#Python also has many built-in functions that return a boolean value, like the isinstance() function,
#which can be used to determine if an object is of a certain data type

#Example: Check if an object is an integer or not:
x = 200
print(isinstance(x, int))

#PYTHON OPERATORS
"""
Python divides the operators in the following groups:

Arithmetic operators
Assignment operators
Comparison operators
Logical operators
Identity operators
Membership operators
Bitwise operators
"""
#PYTHON ARITHMETIC OPERATORS
"""
Arithmetic operators are used with numeric values to perform common mathematical operations:

Operator   	Name	       Example
+	        Addition	      x + y	
-	        Subtraction	    x - y	
*       	Multiplication  x * y	
/	        Division	      x / y	
%	        Modulus	        x % y	
**	      Exponentiation  x ** y
//	      Floor division  x // y

"""
#PYTHON ASSIGNMENT OPERATORS
"""
Assignment operators are used to assign values to variables:

Operator	 Example	     Same As
=	          x = 5	        x = 5	
+=	        x += 3	      x = x + 3	
-=	        x -= 3	      x = x - 3	
*=	        x *= 3	      x = x * 3	
/=	        x /= 3	      x = x / 3	
%=	        x %= 3	      x = x % 3	
//=	        x //= 3	      x = x // 3	
**=	        x **= 3	      x = x ** 3	
&=	        x &= 3	      x = x & 3	
|=	        x |= 3	      x = x | 3	
^=	        x ^= 3	      x = x ^ 3	
>>=	        x >>= 3	      x = x >> 3	
<<=	        x <<= 3	      x = x << 3	
:=	     print(x := 3)	  x = 3  
                         print(x)
"""
#&  basically adds number on a binary level and anything asides 1 & 1 is 0 then outputs in decimal back(bitwise AND)
#|  basically adds numbers on a binary level and outputs in decimal back (bitwise OR)
#^  basically adds numbers on a binary level, and is 1 when both are not the same i.e. 1 ^ 0 (bitwise XOR)
#>> basically shifts the binary equivalent of the number at the first position by the corresponding number of times to the right (bitwise right shift)

#<< basically shifts the binary equivalent of the number at the last position by the corresponding number of times to the left (bitwise left shift)
#(However, << and >> doesn't follow the same principle directly. When the first number is or becomes 1, it automaically
#adds 0 to the back)

#PYTHON COMPARISON OPERATORS
"""
Comparison operators are used to compare two values:

Operator	  Name	               Example
==	        Equal	                x == y	
!=	      Not equal	              x != y	
>	       Greater than	            x > y	
<	         Less than	            x < y	
>=	  Greater than or equal to	  x >= y	
<=	   Less than or equal to	    x <= y
"""
#PYTHON LOGICAL OPEARATORS
"""
Logical operators are used to combine conditional statements:

Operator	       Description	                                            Example
and 	     Returns True if both statements are true	                  x < 5 and  x < 10	
or	       Returns True if one of the statements is true	            x < 5 or x < 4	
not	       Reverse the result, returns False if the result is true    not(x < 5 and x < 10)
"""
#PYTHON IDENTITY OPEARATORS
"""
Identity operators are used to compare the objects, not if they are equal, but if they are actually the same object, with the same memory location:

Operator	       Description	                                     Example
is 	       Returns True if both variables are the same object     	x is y	
is not	   Returns True if both variables are not the same object	  x is not y
"""
#PYTHON MEMEBERSHIP OPERATORS
"""
Membership operators are used to test if a sequence is presented in an object:

Operator	       Description	                                                                 Example
in 	       Returns True if a sequence with the specified value is present in the object	       x in y	
not in	   Returns True if a sequence with the specified value is not present in the object	   x not in y
"""
#PYTHON BITWISE OPERATORS
"""
Bitwise operators are used to compare (binary) numbers:

Operator	Name	                  Description	                              Example
& 	      AND	               Sets each bit to 1 if both bits are 1	        x & y	
|	        OR	               Sets each bit to 1 if one of two bits is 1	    x | y	
^	        XOR	          Sets each bit to 1 if only one of two bits is 1    	x ^ y	
~       	NOT	                   Inverts all the bits                       	~x	
<<	 Zero fill left shift	 Shift left by pushing zeros in from the right    x << 2	
                                and let the leftmost bits fall off
>>	 Signed right shift	   Shift right by pushing copies of the leftmost    x >> 2
                            bit in from the left, and let the rightmost 
                                          bits fall off
"""


#OPERATOR PRECEDENCE
"""
Operator     	                 Description
()	                           Parentheses	
**	                          Exponentiation	
+x  -x  ~x	            Unary plus, unary minus, and bitwise NOT	
*  /  //  %	         Multiplication, division, floor division, and modulus	
+  -	                     Addition and subtraction	
<<  >>	                   Bitwise left and right shifts	
&	                              Bitwise AND	
^	                              Bitwise XOR	
|                             	Bitwise OR	
==  !=  >  >=  <  <=        is  is not  in  not in 	Comparisons, identity, and membership operators	
not	                             Logical NOT	
and                               	AND	
or	                                OR	

#If two operators have the same precedence, the expression is evaluated from left to right.
"""


#PYTHON LISTS
#List Length: To determine how many items a list has, use the len() function:
#Example: Print the number of items in the list:
thislist = ["apple", "banana", "cherry"]
print(len(thislist))

#From Python's perspective, lists are defined as objects with the data type 'list':
type() #<class 'list'>

#THE list() CONSTRUCTOR, i.e
#Using the list() constructor to make a List:
thislist = list(("apple", "banana", "cherry")) # note the double round-brackets
print(thislist)

#PYTHON COLLECTIONS (ARRAYS)
#There are four collection data types in the Python programming language:
"""
List is a collection which is ordered and changeable. Allows duplicate members.
Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
Dictionary is a collection which is ordered** and changeable. No duplicate members.
"""
#Set items are unchangeable, but you can remove and/or add items whenever you like.
#As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.

#*When choosing a collection type, it is useful to understand the properties of that type. Choosing the right
#type for a particular data set could mean retention of meaning, and, it could mean an increase in efficiency
#or security.*

#ACCESS LIST ITEMS
#List items are indexed and you can access them by referring to the index number:
#Example: Print the second item of the list:
thislist = ["apple", "banana", "cherry"]
print(thislist[1])

#Negative Indexing: Negative indexing means start from the end
#-1 refers to the last item, -2 refers to the second last item etc.
#Example: Print the last item of the list:
thislist = ["apple", "banana", "cherry"]
print(thislist[-1])

#Yes — negative indexing is often the preferred method when dealing with the end of a
#list (last items, slices, comparisons).
#Normal indexing (list[0], list[1]) is better for items at the beginning or when exact positions are known.

#Range of Indexes
#You can specify a range of indexes by specifying where to start and where to end the range.
#When specifying a range, the return value will be a new list with the specified items.

#Example
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:5])

#By leaving out the start value, the range will start at the first item:
#Example: This example returns the items from the beginning to, but NOT including, "kiwi":
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[:4])

#By leaving out the end value, the range will go on to the end of the list:
#Example: This example returns the items from "cherry" to the end:
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:])


#Range of Negative Indexes
#Specify negative indexes if you want to start the search from the end of the list:

#Example: This example returns the items from "orange" (-4) to, but NOT including "mango" (-1):
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[-4:-1])

#Check if Item Exists: To determine if a specified item is present in a list use the in keyword:
#Example: Check if "apple" is present in the list:

thislist = ["apple", "banana", "cherry"]
if "apple" in thislist:
  print("Yes, 'apple' is in the fruits list")

#PYTHON CHANGE LIST ITEMS
#To change the value of a specific item, refer to the index number: 
#Example: Change the second item
thislist = ["apple", "banana", "cherry"]
thislist[1] = "blackcurrant"
print(thislist)

#Change a Range of Item Values
#To change the value of items within a specific range, define a list with the new values, and refer to
#the range of index numbers where you want to insert the new values:

#Example: Change the values "banana" and "cherry" with the values "blackcurrant" and "watermelon"
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[1:3] = ["blackcurrant", "watermelon"]
print(thislist)

#If you insert more items than you replace, the new items will be inserted where you specified, and the
#remaining items will move accordingly:
#Example: Change the second value by replacing it with two new values:
thislist = ["apple", "banana", "cherry"]
thislist[1:2] = ["blackcurrant", "watermelon"]
print(thislist) #['apple', 'blackcurrant', 'watermelon', 'cherry']

"""
Note: The length of the list will change when the number of items inserted does not
match the number of items replaced.
"""
#If you insert less items than you replace, the new items will be inserted where you specified, and the
#remaining items will move accordingly:
#Example: Change the second and third value by replacing it with one value:
thislist = ["apple", "banana", "cherry"]
thislist[1:3] = ["watermelon"]
print(thislist) #['apple', 'watermelon']

#Insert Items
#To insert a new list item, without replacing any of the existing values, we can use the insert() method.
#The insert() method inserts an item at the specified index:

#Example: Insert "watermelon" as the third item:

thislist = ["apple", "banana", "cherry"]
thislist.insert(2, "watermelon")
print(thislist)

#To insert multiple items at specific positions, this can be used;
thislist = ["apple", "banana", "cherry"]

# Insert two items starting at index 2
thislist[2:2] = ["watermelon", "orange"]

print(thislist)
# ['apple', 'banana', 'watermelon', 'orange', 'cherry']
#However, if you wish to insert different and different index positions;
thislist = ["apple", "banana", "cherry"]

items_to_insert = [(1, "mango"), (3, "kiwi")]

for index, item in sorted(items_to_insert, reverse=True):#reverse=True makes sure that the inserting at lower indexes does not change the position of other inserts
  thislist[index:index] = [item]

print(thislist)
# ['apple', 'mango', 'banana', 'kiwi', 'cherry']

#PYTHON - ADD LIST ITEMS

#Append Items: To add an item to the end of the list, use the append() method:
thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
print(thislist)

#Extend List: To append elements from another list to the current list, use the extend() method.
#Example: Add the elements of tropical to thislist:

thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)
#Add Any Iterable
#The extend() method does not have to append lists, you can add any iterable object (tuples, sets, dictionaries etc.).

#Example: Add elements of a tuple to a list:

thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange")
thislist.extend(thistuple)
print(thislist)

#PYTHON - REMOVE LIST ITEMS
#Remove Specified Item: The remove() method removes the specified item.
#Example: Remove "banana":

thislist = ["apple", "banana", "cherry"]
thislist.remove("banana")
print(thislist)
#If there are more than one item with the specified value, the remove() method removes the first occurrence:
thislist = ["apple", "banana", "cherry", "banana", "kiwi"]#Remove the first occurrence of "banana":
thislist.remove("banana")
print(thislist)

#Remove Specified Index
#The pop() method removes the specified index.

thislist = ["apple", "banana", "cherry"]
thislist.pop(1)#Remove the second item
print(thislist)
#If you do not specify the index, the pop() method removes the last item.

thislist = ["apple", "banana", "cherry"]
thislist.pop()#Remove the last item
print(thislist)

#The del keyword also removes the specified index:
thislist = ["apple", "banana", "cherry"]
del thislist[0] #Remove the first item
print(thislist)

#The del keyword can also delete the list completely.
thislist = ["apple", "banana", "cherry"]
del thislist#Delete the entire list

#Clear the List
#The clear() method empties the list.
#The list still remains, but it has no content.

thislist = ["apple", "banana", "cherry"]
thislist.clear()#Clear the list content
print(thislist) #The difference is an empty list remains while the del deletes it entirely


#PYTHON - LOOP LISTS
#Loop Through a List
#You can loop through the list items by using a for loop:

#Example: Print all items in the list, one by one:

thislist = ["apple", "banana", "cherry"]
for x in thislist:
  print(x)

#Loop Through the Index Numbers
#You can also loop through the list items by referring to their index number.

#Use the range() and len() functions to create a suitable iterable.
#Example: Print all items by referring to their index number:

thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])#The iterable created in the example is [0, 1, 2].

#Using a While Loop
#You can loop through the list items by using a while loop.
#Use the len() function to determine the length of the list, 
#then start at 0 and loop your way through the list items by referring to their indexes.
 
#Remember to increase the index by 1 after each iteration.
#Example: Print all items, using a while loop to go through all the index numbers

thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1

#Looping Using List Comprehension
#List Comprehension offers the shortest syntax for looping through lists:

#Example: A short hand for loop that will print all items in a list:

thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]



#PYTHON- LIST COMPREHENSION
#List comprehension offers a shorter syntax when you want to create a new list based on the
#values of an existing list.

#Example:
#Based on a list of fruits, you want a new list, containing only the fruits with the letter "a" in the name.
#Without list comprehension you will have to write a for statement with a conditional test inside:

#A.
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
  if "a" in x:
    newlist.append(x)

print(newlist)

#B. For first letter with a;
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
  if x.startswith("a"):    #checks only the beginning
    newlist.append(x)

print(newlist)

#C. For any letter with a particular letter in a particular index;
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
  if len(x) > 1 and x[1] == "a":   # make sure the word has at least 2 letters
    newlist.append(x)

print(newlist)

#With list comprehension you can do all that with only one line of code:
#A.
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if "a" in x]
print(newlist)

#B.
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if x.startswith("a")]
print(newlist)

#C.
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if len(x) > 1 and x[1] == "a"]
print(newlist)


#Even more general: make it flexible
#Instead of hardcoding x[1] or x[2], you can use a variable for the position you want:

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
position = 3   # e.g., 3rd letter
newlist = [x for x in fruits if len(x) >= position and x[position-1] == "a"]
print(newlist)

#FOR LIST COMPREHENSION, THE SYNTAX
#newlist = [expression for item in iterable if condition == True]
#The return value is a new list, leaving the old list unchanged.

#CONDITION:The condition is like a filter that only accepts the items that evaluate to True.
#Example: Only accept items that are not "apple":
newlist = [x for x in fruits if x != "apple"]

#The condition if x != "apple"  will return True for all elements other than "apple", making the new list
#contain all fruits except "apple". The condition is optional and can be omitted:

#Example: With no if statement:
newlist = [x for x in fruits]

#ITERABLE: The iterable can be any iterable object, like a list, tuple, set etc.
#Example: You can use the range() function to create an iterable:
newlist = [x for x in range(10)]

#Same example, but with a condition:
#Example: Accept only numbers lower than 5:
newlist = [x for x in range(10) if x < 5]

#EXPRESSION: The expression is the current item in the iteration, but it is also the outcome, which you can
#manipulate before it ends up like a list item in the new list:

#Example: Set the values in the new list to upper case:
newlist = [x.upper() for x in fruits]

#You can set the outcome to whatever you like:
#Example: Set all values in the new list to 'hello':

newlist = ['hello' for x in fruits]

#The expression can also contain conditions, not like a filter, but as a way to manipulate the outcome:

#Example: Return "orange" instead of "banana":
newlist = [x if x != "banana" else "orange" for x in fruits]
#The expression in the example above says: "Return the item if it is not banana, if it is banana return orange".


#PYTHON - SORT LISTS
#Sort List Alphanumerically
#List objects have a sort() method that will sort the list alphanumerically, ascending, by default:

#Example: Sort the list alphabetically
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
print(thislist)

#Example: Sort the list numerically
thislist = [100, 50, 65, 82, 23]
thislist.sort()
print(thislist)
#It doesn't support various data types in the same list in the same list
#However, there are work arounds...
mylist = [3, "apple", 9, True, 4.5, False]
print(sorted(mylist, key=str)) #converts everything to string

#or creatinga universal sort..
def universal_sort(lst):
    def sort_key(item):
        # Assign a rank to each type so sorting is predictable
        if isinstance(item, bool):
            return (0, int(item))       # False(0), True(1)
        elif isinstance(item, int):
            return (1, item)            # Integers
        elif isinstance(item, float):
            return (2, item)            # Floats
        elif isinstance(item, str):
            return (3, item.lower())    # Strings (case-insensitive)
        else:
            return (4, str(item))       # Fallback: convert to string
    
    return sorted(lst, key=sort_key)

mylist = [3, "apple", True, 4.5, "Banana", False, 10, "cherry", 2.7]

print(universal_sort(mylist))


#Sort Descending: To sort descending, use the keyword argument reverse = True:
#Example: Sort the list descending

thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse = True)
print(thislist)
#numerically...
thislist = [100, 50, 65, 82, 23]
thislist.sort(reverse = True)
print(thislist)

#Customize Sort Function
#You can also customize your own function by using the keyword argument key = function.
#The function will return a number that will be used to sort the list (the lowest number first):

#Example: Sort the list based on how close the number is to 50:

def myfunc(n):
  return abs(n - 50)

thislist = [100, 50, 65, 82, 23]
thislist.sort(key = myfunc)
print(thislist)

#Case Insensitive Sort
#By default the sort() method is case sensitive, resulting in all capital letters being sorted before lower case letters:

#Example: Case sensitive sorting can give an unexpected result
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort()
print(thislist)
#Luckily we can use built-in functions as key functions when sorting a list.
#So if you want a case-insensitive sort function, use str.lower as a key function:
#Example: Perform a case-insensitive sort of the list

thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key = str.lower)
print(thislist)

#Reverse Order
#What if you want to reverse the order of a list, regardless of the alphabet?
#The reverse() method reverses the current sorting order of the elements.

#Example: Reverse the order of the list items
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.reverse()
print(thislist)


#PYTHON - COPY LISTS
#Copy a List:
    #You cannot copy a list simply by typing list2 = list1, because: list2 will only be a reference to list1, 
    #and changes made in list1 will automatically also be made in list2.

#Use the copy() method: You can use the built-in List method copy() to copy a list.

#Example
#Make a copy of a list with the copy() method:

thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
print(mylist)

#Another way to make a copy is to use the built-in method list().
#Use the list() method
#Example: Make a copy of a list with the list() method:

thislist = ["apple", "banana", "cherry"]
mylist = list(thislist)
print(mylist)

#You can also make a copy of a list by using the : (slice) operator.
#Use the slice Operator
#Example: Make a copy of a list with the : operator

thislist = ["apple", "banana", "cherry"]
mylist = thislist[:]
print(mylist)

#PYTHON - JOIN LISTS
#Join Two Lists:
#There are several ways to join, or concatenate, two or more lists in Python.
#One of the easiest ways are by using the + operator.

#Example: Join two list

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list3 = list1 + list2
print(list3)

#Another way to join two lists is by appending all the items from list2 into list1, one by one:
#Example: Append list2 into list1:
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]

for x in list2:
  list1.append(x)

print(list1)
#Or you can use the extend() method, where the purpose is to add elements from one list to another list:
#Example:Use the extend() method to add list2 at the end of list1:
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]

list1.extend(list2)
print(list1)

#PYTHON LIST METHODS
"""
Method        	                   Description
append()      	         Adds an element at the end of the list
clear()	                 Removes all the elements from the list
copy()	                      Returns a copy of the list
count()	           Returns the number of elements with the specified value
extend()	     Add the elements of a list (or any iterable), to the end of the current list
index()	        Returns the index of the first element with the specified value
insert()               	Adds an element at the specified position
pop()	                  Removes the element at the specified position
remove()	              Removes the item with the specified value
reverse()                	Reverses the order of the list
sort()	                          Sorts the list
"""
#Python List count() Method
#Example: Return the number of times the value "cherry" appears in the fruits list:
fruits = ['apple', 'banana', 'cherry']
x = fruits.count("cherry")   #The count() method returns the number of elements with the specified value.

#Python List index() Method
#Example: What is the position of the value "cherry":
fruits = ['apple', 'banana', 'cherry']
x = fruits.index("cherry") #The index() method returns the position at the first occurrence of the specified value.
#Example: Find the postion of 'cherry', but start the search at position 4:
fruits = ['apple', 'banana', 'cherry', 'kiwi', 'mango', 'orange', 'cherry']
x = fruits.index("cherry", 4)
print(x)



#PYTHON TUPLES
mytuple = ("apple", "banana", "cherry")
#Tuples are used to store multiple items in a single variable.

#Tuple is one of 4 built-in data types in Python used to store collections of data, 
#the other 3 are List, Set, and Dictionary, all with different qualities and usage.

#A tuple is a collection which is ordered and unchangeable.

#Tuples are written with round brackets.
#Example: Create a Tuple
thistuple = ("apple", "banana", "cherry")
print(thistuple)

#TUPLE ITEMS:
#Tuple items are ordered, unchangeable, and allow duplicate values.
#Tuple items are indexed, the first item has index [0], the second item has index [1] etc.

#ORDERED:
#When we say that tuples are ordered, it means that the items have a defined order, and that order will not change.

#UNCHANGEABLE:
#Tuples are unchangeable, meaning that we cannot change, add or remove items after the tuple has been created.

#ALLOW DUPLICATES:
#Since tuples are indexed, they can have items with the same value:
#Example: Tuples allow duplicate values

thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple)

#TUPLE LENGTH:
#To determine how many items a tuple has, use the len() function:
#Example: Print the number of items in the tuple

thistuple = ("apple", "banana", "cherry")
print(len(thistuple))

#CREATE A TUPLE WITH ONE ITEM:
#To create a tuple with only one item, you have to add a comma after the item,
#otherwise Python will not recognize it as a tuple.
#Example: One item tuple, remember the comma
thistuple = ("apple",)
print(type(thistuple))

#NOT a tuple
thistuple = ("apple")
print(type(thistuple))

#TUPLE ITEMS - DATA TYPES:
#Tuple items can be of any data type
#A tuple can contain different data types:
#Example: A tuple with strings, integers and boolean values:
tuple1 = ("abc", 34, True, 40, "male")

#type():
#From Python's perspective, tuples are defined as objects with the data type 'tuple'
#Example: What is the data type of a tuple?
mytuple = ("apple", "banana", "cherry")
print(type(mytuple))

#THE tuple() CONSTRUCTOR
#It is also possible to use the tuple() constructor to make a tuple.
#Example: Using the tuple() method to make a tuple:

thistuple = tuple(("apple", "banana", "cherry")) # note the double round-brackets
print(thistuple)

#PYTHON - ACCESS TUPLE ITEMS

#You can access tuple items by referring to the index number, inside square brackets:
#Example: Print the second item in the tuple:
thistuple = ("apple", "banana", "cherry")
print(thistuple[1])

#NEGATIVE INDEXING:
#Negative indexing means start from the end
#-1 refers to the last item, -2 refers to the second last item etc.

#Example: Print the last item of the tuple:
thistuple = ("apple", "banana", "cherry")
print(thistuple[-1])

#CHECK IF ITEMS EXIST:
#To determine if a specified item is present in a tuple use the in keyword
#Example: Check if "apple" is present in the tuple:
thistuple = ("apple", "banana", "cherry")
if "apple" in thistuple:
  print("Yes, 'apple' is in the fruits tuple")

#PYTHON - UPDATE TUPLES:
#Tuples are unchangeable, meaning that you cannot change, add, or remove items once the tuple is created.

#But there are some workarounds....

#Change Tuple Values
#You can convert the tuple into a list, change the list, and convert the list back into a tuple.
#Example: Convert the tuple into a list to be able to change it:
x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)

print(x)

#Add Items:
#Since tuples are immutable, they do not have a built-in append() method, but there are other ways to add items 
#to a tuple.
'''
1. Convert into a list: Just like the workaround for changing a tuple, you can convert it into a list, 
add your item(s), and convert it back into a tuple.
'''
#Example: Convert the tuple into a list, add "orange", and convert it back into a tuple:
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.append("orange")
thistuple = tuple(y)
'''
2. Add tuple to a tuple. You are allowed to add tuples to tuples, so if you want to add one item, (or many), 
create a new tuple with the item(s), and add it to the existing tuple:
'''
#Example: Create a new tuple with the value "orange", and add that tuple
thistuple = ("apple", "banana", "cherry")
y = ("orange",)
thistuple += y
print(thistuple)

#Remove Items:
#Tuples are unchangeable, so you cannot remove items from it, but you can use the same workaround as we
#used for changing and adding tuple items:
#Example: Convert the tuple into a list, remove "apple", and convert it back into a tuple:

thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.remove("apple")
thistuple = tuple(y)
#Or you can delete the tuple completely:

#Example: The del keyword can delete the tuple completely:
thistuple = ("apple", "banana", "cherry")
del thistuple
print(thistuple) #this will raise an error because the tuple no longer exists

#PYTHON UNPACK TUPLES
#Unpacking a Tuple:

#When we create a tuple, we normally assign values to it. This is called "packing" a tuple:
#Example: Packing a tuple
fruits = ("apple", "banana", "cherry")
#But, in Python, we are also allowed to extract the values back into variables. This is called "unpacking":

#Example:Unpacking a tuple
fruits = ("apple", "banana", "cherry")

(green, yellow, red) = fruits

print(green)
print(yellow)
print(red)    #Note: The number of variables must match the number of values in the tuple, if not, you must use an 
              #asterisk to collect the remaining values as a list.
#Using Asterisk*
#If the number of variables is less than the number of values, you can add an * to the variable name and 
#the values will be assigned to the variable as a list:

#Example: Assign the rest of the values as a list called "red":
fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
(green, yellow, *red) = fruits
print(green)
print(yellow)
print(red)
#If the asterisk is added to another variable name than the last, Python will assign values to the variable 
#until the number of values left matches the number of variables left.

#Example: Add a list of values the "tropic" variable:
fruits = ("apple", "mango", "papaya", "pineapple", "cherry")
(green, *tropic, red) = fruits
print(green)
print(tropic)
print(red)
#For multiple lists from same tuple
fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

(list1, list2, list3) = fruits[0], fruits[1:3], fruits[3:]

print(list1)
print(list2)
print(list3)
#This method bascically creates subsets which could contain any value within the slice

#PYTHON - LOOP TUPLES

#Using a for loop
#You can loop through the tuple items by using a for loop.
#Example: Iterate through the items and print the values:
thistuple = ("apple", "banana", "cherry")
for x in thistuple:
  print(x)

#Loop Through the Index Numbers
#You can also loop through the tuple items by referring to their index number.
#Use the range() and len() functions to create a suitable iterable.
#Example: Print all items by referring to their index number
thistuple = ("apple", "banana", "cherry")
for i in range(len(thistuple)):
  print(thistuple[i])

#Using a While Loop
#You can loop through the tuple items by using a while loop.

#Use the len() function to determine the length of the tuple, then start at 0 and loop your way 
#through the tuple items by referring to their indexes.

#Remember to increase the index by 1 after each iteration.
#Example: Print all items, using a while loop to go through all the index numbers
thistuple = ("apple", "banana", "cherry")
i = 0
while i < len(thistuple):
  print(thistuple[i])
  i = i + 1

#PYTHON - JOIN TUPLES
#Join Two Tuples: To join two or more tuples you can use the + operator

#Example: Join two tuples
tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)

tuple3 = tuple1 + tuple2
print(tuple3)  

#Multiply Tuples: If you want to multiply the content of a tuple a given number of times, 
#you can use the * operator

#Example: Multiply the fruits tuple by 2
fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2

print(mytuple)

#PYTHON - TUPLE METHODS
#Python has two built-in methods that you can use on tuples.
'''
Method	                               Description
count()	                      Returns the number of times a specified value occurs in a tuple
index()	             Searches the tuple for a specified value and returns the position of where it was found
'''

#PYTHON SETS
myset = {"apple", "banana", "cherry"}

#Sets are used to store multiple items in a single variable.

#A set is a collection which is unordered, unchangeable*, and unindexed.

#* Note: Set items are unchangeable, but you can remove items and add new items.
#Sets are written with curly brackets.
#Example: Create a Set
thisset = {"apple", "banana", "cherry"}
#Note: Sets are unordered, so you cannot be sure in which order the items will appear.

#Set Items: Set items are unordered, unchangeable, and do not allow duplicate values.

#Unordered:
#Means that the items in a set do not have a defined order. Set items can appear in a different order every 
#time you use them, and cannot be referred to by index or key.

#Unchangeable:
#Set items are unchangeable, meaning that we cannot change the items after the set has been created. Once a set is
#created, you cannot change its items, but you can remove items and add new items.
#Duplicates Not Allowed:
#  
#Sets cannot have two items with the same value.
#Example: Duplicate values will be ignored:

thisset = {"apple", "banana", "cherry", "apple"}
print(thisset)              #{'apple', 'cherry', 'banana'}
#Note: The values True and 1 are considered the same value in sets, and are treated as duplicates
#Example:

thisset = {"apple", "banana", "cherry", True, 1, 2}
print(thisset)     #{'apple', 'cherry', 2, True, 'banana'}
#Note: The values False and 0 are considered the same value in sets, and are treated as duplicates
#Example:

thisset = {"apple", "banana", "cherry", False, True, 0}
print(thisset)

#Get the Length of a Set
#To determine how many items a set has, use the len() function.
#Example:
thisset = {"apple", "banana", "cherry"}
print(len(thisset))

#PYTHON - ACCESS SET ITEMS
#You cannot access items in a set by referring to an index or a key.
#But you can loop through the set items using a for loop, or ask if a 
#specified value is present in a set, by using the in keyword.

#Example: Loop through the set, and print the values:
thisset = {"apple", "banana", "cherry"}

for x in thisset:
  print(x)

#Check if "banana" is present in the set:
thisset = {"apple", "banana", "cherry"}
print("banana" in thisset)

#PYTHON - ADD SET ITEMS
#To add one item to a set use the add() method.

#Example:Add an item to a set, using the add() method
thisset = {"apple", "banana", "cherry"}
thisset.add("orange")

print(thisset)
#To add more than one item to a set use the update() method.
#Example: Add multiple items to a set, using the update() method
thisset = {"apple", "banana", "cherry"}
thisset.update(["orange", "mango", "grapes"])
print(thisset)
#Add Sets: To add items from another set into the current set, use the update() method.

#Example: Add elements from tropical into thisset:
thisset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}
thisset.update(tropical)

print(thisset)

#Add Any Iterable
#The object in the update() method does not have to be a set, it can be any iterable object (tuples, lists, dictionaries etc.).

#Example: Add elements of a list to at set:
thisset = {"apple", "banana", "cherry"}
mylist = ["kiwi", "orange"]

thisset.update(mylist)

print(thisset)

#PYTHON - REMOVE SET ITEMS
#To remove an item in a set, use the remove(), or the discard() method.
#Example: Remove "banana" by using the remove() method:
thisset = {"apple", "banana", "cherry"}
thisset.remove("banana") #\.discard("banana")

print(thisset)
#Note: If the item to remove does not exist, remove() will raise an error.
#Note: If the item to remove does not exist, discard() will NOT raise an error.

#You can also use the pop() method to remove an item, but this method will remove a random item,
#so you cannot be sure what item that gets removed.

#The return value of the pop() method is the removed item.
#Example: Remove a random item by using the pop() method
thisset = {"apple", "banana", "cherry"}
x = thisset.pop()

print(x)
print(thisset) #Note: Sets are unordered, so when using the pop() method, you do not know which item that gets removed.

#The clear() method empties the set.
#The set still remains, but it has no content.
thisset = {"apple", "banana", "cherry"}
thisset.clear()
print(thisset)

#The del keyword will delete the set completely:

thisset = {"apple", "banana", "cherry"}
del thisset

print(thisset)   #this will raise an error because the set no longer exists

#PYTHON - LOOP SETS
#You can loop through the set items by using a for loop:
#Example: Loop through the set, and print the values:
thisset = {"apple", "banana", "cherry"}
for x in thisset:
  print(x)

#PYTHON - JOIN SETS
#There are several ways to join two or more sets in Python:

#1. The union() and update() methods joins all items from both sets.
#2. The intersection() method keeps ONLY the duplicates.
#3. The difference() method keeps the items from the first set that are not in the other set(s).
#4. The symmetric_difference() method keeps all items EXCEPT the duplicates.

#UNION:The union() method returns a new set with all items from both sets.
#Example: Join set1 and set2 into a new set
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set3 = set1.union(set2)
print(set3)
#You can use the | operator instead of the union() method, and you will get the same result.
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = set1 | set2
print(set3)

#Join Multiple Sets: All the joining methods and operators can be used to join multiple sets.

#When using a method, just add more sets in the parentheses, separated by commas:

#Example: Join multiple sets with the union() method:
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {"John", "Elena"}
set4 = {"apple", "bananas", "cherry"}

myset = set1.union(set2, set3, set4)
print(myset)
#When using the | operator, separate the sets with more | operators:
#Example: Use | to join two sets:
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {"John", "Elena"}
set4 = {"apple", "bananas", "cherry"}

myset = set1 | set2 | set3 |set4
print(myset)

#Join a Set and a Tuple:
  #The union() method allows you to join a set with other data types, like lists or tuples.
  #The result will be a set.

#Example: Join a set with a tuple
x = {"a", "b", "c"}
y = (1, 2, 3)

z = x.union(y)
print(z)
#Note: The  | operator only allows you to join sets with sets, and not with other data 
#types like you can with the union() method.

#UPDATE: The update() method inserts all items from one set into another. 
#The update() changes the original set, and does not return a new set.

#Example: The update() method inserts the items in set2 into set1
set1 = {"a", "b" , "c"}
set2 = {1, 2, 3}

set1.update(set2)
print(set1)
#You can use the |= operator instead of the update() method, and you will get the same result.
set1 = {"a", "b" , "c"}
set2 = {1, 2, 3}
set1 |= set2
print(set1)
#Note: Both union() and update() will exclude any duplicate items.

#INTERSECTION: Keep ONLY the duplicates. The intersection() method will return a new set, that only contains the
#items that are present in both sets.
#Example: Join set1 and set2, but keep only the duplicates:
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.intersection(set2)
print(set3)
#You can use the & operator instead of the intersection() method, and you will get the same result.
#Example: Use & to join two sets
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1 & set2
print(set3)
#Note: The & operator only allows you to join sets with sets, and not with other data types like you can 
#with the intersection() method.

#INTERSECTION_UPDATE: The intersection_update() method will also keep ONLY the duplicates, but it will 
#change the original set instead of returning a new set.
#Example: Keep the items that exist in both set1 and set2:
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set1.intersection_update(set2)
print(set1)   #{'apple'}
#The &= operator can be used instead of the intersection_update() method, and you will get the same result.
#It only allows you to join sets with sets, and not with other data types like you can with the 
#intersection_update() method.
#Example: Keep the items that exist in both set1 and set2:
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set1 &= set2
print(set1)

#DIFFERENCE: The difference() method will return a new set that will contain only the items from the first set 
#that are not present in the other set.
#Example: Keep all items from set1 that are not in set2:
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.difference(set2)

print(set3)   #{'banana', 'cherry'}
#You can use the - operator instead of the difference() method, and you will get the same result.
#Example: Use - to join two sets
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1 - set2
print(set3)
#Note: The - operator only allows you to join sets with sets, and not with other data types like you can 
#with the difference() method.

#DIFFERENCE_UPDATE: The difference_update() method will also keep the items from the first set that are 
#not in the other set, but it will change the original set instead of returning a new set.

#Example: Use the difference_update() method to keep the items that are not present in both sets
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.difference_update(set2)
print(set1)
#The -= operator can be used instead of the difference_update() method, and you will get the same result.

#SYMMETRIC_DIFFERENCE: The symmetric_difference() method will keep only the elements that are NOT present 
#in both sets.
#Example: Keep the items that are not present in both sets
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.symmetric_difference(set2)

print(set3)
#You can use the ^ operator instead of the symmetric_difference() method, and you will get the same result.

#SYMMETRIC_DIFFERENCE_UPDATE: The symmetric_difference_update() method will also keep all but the duplicates, 
#but it will change the original set instead of returning a new set.

#Example: Use the symmetric_difference_update() method to keep the items that are not present in both sets
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.symmetric_difference_update(set2)
print(set1)

#PYTHON FROZENSET:
#frozenset is an immutable version of a set. Like sets, it contains unique, unordered, unchangeable elements. 
#Unlike sets, elements cannot be added or removed from a frozenset.

#Creating a frozenset: Use the frozenset() constructor to create a frozenset from any iterable.

#Example: Create a frozenset and check its type
x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))

#Frozenset Methods
#Being immutable means you cannot add or remove elements. However, frozensets support 
#all non-mutating operations of sets.

'''
Method	                  Shortcut	                                Description
copy()	 	                                                     Returns a shallow copy	
difference()	                -	                       Returns a new frozenset with the difference	
intersection()	              &	                      Returns a new frozenset with the intersection	
isdisjoint()	                                    	Returns whether two frozensets have an intersection	or not
issubset()	               <= / <	               Returns True if this frozenset is a (proper) subset of another	
issuperset()	             >= / >	               Returns True if this frozenset is a (proper) superset of another	
symmetric_difference()	      ^	                       Returns a new frozenset with the symmetric differences	
union()                      	|	                           Returns a new frozenset containing the union
'''

#isdisjoint():
#1. True if the two sets have no elements in common
#2. False if they share at least one element

#issubset():
#1. a.issubset(b)
#Returns True if every element of a is also in b.

#2. a <= b
#Same as .issubset(b) — checks if a is a subset of b (including equality, i.e. It will return True if all elements 
#of a are in b, even if a and b are exactly the same set).

#3. a < b
#Checks if a is a proper subset of b, meaning:
#i. All elements of a are in b, and
#ii. a is not equal to b.

#issuperset():
#1. a.issuperset(b): Returns True if all elements of b are in a
#2. a >= b:	Same as .issuperset(b) → checks if a is a superset of b (including equality)

#3. a > b: Checks if a is a proper superset of b → means a contains all of b’s elements and is not equal to b

#PYTHON DICTIONARIES:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict)
#Dictionaries are used to store data values in key:value pairs.
#A dictionary is a collection which is ordered*, changeable and do not allow duplicates.
#As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.
#Dictionaries are written with curly brackets, and have keys and values:

#Example: Print the "brand" value of the dictionary
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict["brand"])

#Duplicates Not Allowed: Dictionaries cannot have two items with the same key
#Example: Duplicate values will overwrite existing values
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "year": 2020
}
print(thisdict)    #{'brand': 'Ford', 'model': 'Mustang', 'year': 2020}

#THE dict() CONSTRUCTOR: It is also possible to use the dict() constructor to make a dictionary.

#Example: Using the dict() method to make a dictionary
thisdict = dict(name = "John", age = 36, country = "Norway")
print(thisdict)

#PYTHON - ACCESS DICTIONARY ITEMS
#You can access the items of a dictionary by referring to its key name, inside square brackets:

#Example: Get the value of the "model" key
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict["model"]
#There is also a method called get() that will give you the same result:

#Example: Get the value of the "model" key
x = thisdict.get("model")

#GET KEYS: The keys() method will return a list of all the keys in the dictionary.
#Example: Get a list of the keys
x = thisdict.keys()
#The list of the keys is a view of the dictionary, meaning that any changes done to the dictionary will be 
#reflected in the keys list.

#Example: Add a new item to the original dictionary, and see that the keys list gets updated as well
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.keys()

print(x) #before the change

car["color"] = "white"

print(x) #after the change

#GET VALUES: The values() method will return a list of all the values in the dictionary.
#Example: Get a list of the values
x = thisdict.values()

#The list of the values is a view of the dictionary, meaning that any changes done to the dictionary will be 
#reflected in the values list.
#Example: Make a change in the original dictionary, and see that the values list gets updated as well
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.values()

print(x) #before the change

car["year"] = 2020

print(x) #after the change
#Example: Add a new item to the original dictionary, and see that the values list gets updated as well
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.values()

print(x) #before the change

car["color"] = "red"

print(x) #after the change

#GET ITEMS: The items() method will return each item in a dictionary, as tuples in a list.
#Example: Get a list of the key:value pairs

x = thisdict.items()
#The returned list is a view of the items of the dictionary, meaning that any changes done to the dictionary 
#will be reflected in the items list.

#Example: Make a change in the original dictionary, and see that the items list gets updated as well
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.items()

print(x) #before the change

car["year"] = 2020

print(x) #after the change
#Example: Add a new item to the original dictionary, and see that the items list gets updated as well
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.items()

print(x) #before the change

car["color"] = "red"

print(x) #after the change

#CHECK IF KEY EXISTS: To determine if a specified key is present in a dictionary use the in keyword
#Example: Check if "model" is present in the dictionary
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
if "model" in thisdict:
  print("Yes, 'model' is one of the keys in the thisdict dictionary")

#PYTHON - CHANGE DICTIONARY ITEMS
#You can change the value of a specific item by referring to its key name.
#Example: Change the "year" to 2018
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict["year"] = 2018

#UPDATE DICTIONARIES: The update() method will update the dictionary with the items from the given argument.
#The argument must be a dictionary, or an iterable object with key:value pairs.
#Example: Update the "year" of the car by using the update() method
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.update({"year": 2020})

#PYTHON - ADD DICTIONARY ITEMS
#Adding an item to the dictionary is done by using a new index key and assigning a value to it
#Example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict["color"] = "red"
print(thisdict)
#update()
#The update() method will update the dictionary with the items from a given argument. If the item does not 
#exist, the item will be added.
#The argument must be a dictionary, or an iterable object with key:value pairs.

#Example: Add a color item to the dictionary by using the update() method
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.update({"color": "red"})

#PYTHON - REMOVE DICTIONARY ITEMS
#There are several methods to remove items from a dictionary

#Example: The pop() method removes the item with the specified key name
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.pop("model")
print(thisdict)
#The popitem() method removes the last inserted item (in versions before 3.7, a random item is removed instead)
#Example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.popitem()
print(thisdict)

#The del keyword removes the item with the specified key name:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
del thisdict["model"]
print(thisdict)

#The del keyword can also delete the dictionary completely:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
del thisdict
print(thisdict)    #this will cause an error because "thisdict" no longer exists.

#The clear() method empties the dictionary:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.clear()
print(thisdict)

#PYTHON - LOOP DICTIONARIES
#You can loop through a dictionary by using a for loop.
#When looping through a dictionary, the return value are the keys of the dictionary, but there are methods 
#to return the values as well.

#Example: Print all key names in the dictionary, one by one
for x in thisdict:
  print(x)

#Print all values in the dictionary, one by one:
for x in thisdict:
  print(thisdict[x])

#You can also use the values() method to return values of a dictionary:
for x in thisdict.values():
  print(x)

#You can use the keys() method to return the keys of a dictionary:
for x in thisdict.keys():
  print(x)

#Loop through both keys and values, by using the items() method:
for x, y in thisdict.items():
  print(x, y)

#PYTHON - COPY DICTIONARIES
#You cannot copy a dictionary simply by typing dict2 = dict1, because: dict2 will only be a reference to dict1, 
#and changes made in dict1 will automatically also be made in dict2.

#There are ways to make a copy, one way is to use the built-in Dictionary method copy().
#Example: Make a copy of a dictionary with the copy() method
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
mydict = thisdict.copy()
print(mydict)

#Another way to make a copy is to use the built-in function dict().
#Example: Make a copy of a dictionary with the dict() function
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
mydict = dict(thisdict)
print(mydict)

#PYTHON - NESTED DICTIONARIES
#A dictionary can contain dictionaries, this is called nested dictionaries.
#Example: Create a dictionary that contains three dictionaries
myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }
}

#Or, if you want to add three dictionaries into a new dictionary:
#Example: Create three dictionaries, then create one dictionary that will contain the other three dictionaries

child1 = {
  "name" : "Emil",
  "year" : 2004
}
child2 = {
  "name" : "Tobias",
  "year" : 2007
}
child3 = {
  "name" : "Linus",
  "year" : 2011
}

myfamily = {
  "child1" : child1,
  "child2" : child2,
  "child3" : child3
}

#ACCESS ITEMS IN NESTED DICTIONARIES: 
#To access items from a nested dictionary, you use the name of the dictionaries, starting with the outer 
#dictionary:

#Example: Print the name of child 2
print(myfamily["child2"]["name"])

#LOOP THROUGH NESTWED DICTIONARIES:
#You can loop through a dictionary by using the items() method like this:

#Example: Loop through the keys and values of all nested dictionaries
for x, obj in myfamily.items():
  print(x)

  for y in obj:
    print(y + ':', obj[y])

#PYTHON DICTIONARY METHODS
#Python has a set of built-in methods that you can use on dictionaries.
'''
Method                                  	Description

clear()	                    Removes all the elements from the dictionary
copy()		                        Returns a copy of the dictionary
fromkeys()		            Returns a dictionary with the specified keys and value
get()	                        	Returns the value of the specified key
items()	                 	Returns a list containing a tuple for each key value pair
keys()		                   Returns a list containing the dictionary's keys
pop()		                       Removes the element with the specified key
popitem()		                    Removes the last inserted key-value pair
update()		               Updates the dictionary with the specified key-value pairs
values()		                   Returns a list of all the values in the dictionary
'''
#setdefault()	         	Returns the value of the specified key. If the key does not exist: insert the key,
#                                           with the specified value

#Example: Get the value of the "model" key
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict.setdefault("model", "Bronco")
print(x)
#If the specified key does not exist, the key and the specified value will be added to the dictionary:
x = thisdict.setdefault("color", "white")
print(thisdict)
print(x)

#fromkeys(): Returns a dictionary with the specified keys and value
#Example: Create a dictionary with 3 keys, all with the same value
x = ('key1', 'key2', 'key3')
y = 0
thisdict = dict.fromkeys(x, y)
print(thisdict)
#If no value is provided, the values will be set to None:
x = ('key1', 'key2', 'key3')
thisdict = dict.fromkeys(x)
print(thisdict)


#PYTHON - IF...ELSE STATEMENTS
#= Assignment
#== Comparison

#Python supports the usual logical conditions from mathematics:

#Equals: a == b

#Not Equals: a != b

#Less than: a < b

#Less than or equal to: a <= b

#Greater than: a > b

#Greater than or equal to: a >= b

#These conditions can be used in several ways, most commonly in "if statements" and loops.

#An "if statement" is written by using the if keyword.
#Example: If statement
a = 33
b = 200
if b > a:
  print("b is greater than a")

#ELIF
#The elif keyword is Python's way of saying "if the previous conditions were not true, then try this condition".
a = 33
b = 33
if b > a:
  print("b is greater than a")
elif a == b:
  print("a and b are equal")

#ELSE: The else keyword catches anything which isn't caught by the preceding conditions.
a = 200
b = 33
if b > a:
  print("b is greater than a")
elif a == b:
  print("a and b are equal")
else:
  print("a is greater than b")

#SHORT HAND IF
#If you have only one statement to execute, you can put it on the same line as the if statement.
if a > b: print("a is greater than b")

#SHORT HAND IF...ELSE
#If you have only one statement to execute, one for if, and one for else, you can put it all on the same line:

a = 2
b = 330
print("A") if a > b else print("B")
#This technique is known as Ternary Operators, or Conditional Expressions.

#You can also have multiple else statements on the same line:
#Example: One line if else statement, with 3 conditions
a = 330
b = 330
print("A") if a > b else print("=") if a == b else print("B")

#AND
#The and keyword is a logical operator, and is used to combine conditional statements
#Example: Test if a is greater than b, AND if c is greater than a
a = 200
b = 33
c = 500
if a > b and c > a:
  print("Both conditions are True")

#OR
#The or keyword is a logical operator, and is used to combine conditional statements:
#Example:Test if a is greater than b, OR if a is greater than c
a = 200
b = 33
c = 500
if a > b or a > c:
  print("At least one of the conditions is True")

#NOT
#The not keyword is a logical operator, and is used to reverse the result of the conditional statement:
#Example: Test if a is NOT greater than b

a = 33
b = 200
if not a > b:
  print("a is NOT greater than b")

#NESTED IF
#You can have if statements inside if statements, this is called nested if statements.
x = 41

if x > 10:
  print("Above ten,")
  if x > 20:
    print("and also above 20!")
  else:
    print("but not above 20.")

#THE PASS STATEMENT
#if statements cannot be empty, but if you for some reason have an if statement with no content, put in
#the pass statement to avoid getting an error:
a = 33
b = 200

if b > a:
  pass

#PYTHON MATCH...CASE STATEMENT
#The match statement is a control flow statement that allows you to compare a value against a series
#of patterns and execute code based on which pattern matches.
#It is similar to switch-case statements found in other programming languages.
#The match statement was introduced in Python 3.10.
#Syntax:
'''
match subject:
    case pattern1:
        # Code to execute if subject matches pattern1
    case pattern2:
        # Code to execute if subject matches pattern2
    case _:
        # Code to execute if subject doesn't match any pattern
'''
#Example: Using match-case to handle different values of a variable
def http_status(status):
    match status:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500:
            return "Internal Server Error"
        case _:
            return "Unknown Status"
print(http_status(200))  # Output: OK
print(http_status(404))  # Output: Not Found
print(http_status(123))  # Output: Unknown Status
#In this example, the match statement checks the value of the status variable against different cases.
#If a match is found, the corresponding block of code is executed. The underscore (_) case acts as a default case,
#executing if none of the other patterns match.

#W3Schools      
#The match statement is used to perform different actions based on different conditions.

#Instead of writing many if..else statements, you can use the match statement.
# The match statement selects one of many code blocks to be executed.
#match expression:
'''
match expression:
  case x:
    code block
  case y:
    code block
  case z:
    code block
'''

#This is how it works:

#1. The match expression is evaluated once.
#2. The value of the expression is compared with the values of each case.
#3. If there is a match, the associated block of code is executed.

#The example below uses the weekday number to print the weekday name:
day = 4
match day:
  case 1:
    print("Monday")
  case 2:
    print("Tuesday")
  case 3:
    print("Wednesday")
  case 4:
    print("Thursday")
  case 5:
    print("Friday")
  case 6:
    print("Saturday")
  case 7:
    print("Sunday")

#DEFAULT VALUE
#Use the underscore character _ as the last case value if you want a code block to execute when there are
#not other matches
#The case _ will be executed if there is no match:
day = 4
match day:
  case 6:
    print("Today is Saturday")
  case 7:
    print("Today is Sunday")
  case _:
    print("Looking forward to the Weekend")

#The value _ will always match, so it is important to place it as the last case to make it behave as a 
#default case.

#Combine Values
#Use the pipe character | as an or operator in the case evaluation to check for more than one value match in 
#one case:
day = 4
match day:
  case 1 | 2 | 3 | 4 | 5:
    print("Today is a weekday")
  case 6 | 7:
    print("I love weekends!")

#IF STATEMENTS
#You can add if statements in the case evaluation as an extra condition-check:
month = 5
day = 4
match day:
  case 1 | 2 | 3 | 4 | 5 if month == 4:
    print("A weekday in April")
  case 1 | 2 | 3 | 4 | 5 if month == 5:
    print("A weekday in May")
  case _:
    print("No match")


#PYTHON WHILE LOOPS
#With the while loop we can execute a set of statements as long as a condition is true.

#Example:Print i as long as i is less than 6
i = 1
while i < 6:
  print(i)
  i += 1           #Note: remember to increment i, or else the loop will continue forever.
#The while loop requires relevant variables to be ready, in this example we need to define an
#indexing variable, i, which we set to 1.

#The break Statement
#With the break statement we can stop the loop even if the while condition is true:

#Example: Exit the loop when i is 3
i = 1
while i < 6:
  print(i)
  if i == 3:
    break
  i += 1

#The continue Statement
#With the continue statement we can stop the current iteration, and continue with the next:

#Example: Continue to the next iteration if i is 3
i = 0
while i < 6:
  i += 1
  if i == 3:
    continue
  print(i)

#The else Statement
#With the else statement we can run a block of code once when the condition no longer is true:

#Example: Print a message once the condition is false
i = 1
while i < 6:
  print(i)
  i += 1
else:
  print("i is no longer less than 6")

#PYTHON FOR LOOPS
#A for loop is used for iterating over a sequence (that is either a list, a tuple, a dictionary, a set, 
#or a string).

#This is less like the for keyword in other programming languages, and works more like an iterator method as
#found in other object-orientated programming languages.

#With the for loop we can execute a set of statements, once for each item in a list, tuple, set etc.

#Example: Print each fruit in a fruit list:
fruits = ["apple", "banana", "cherry"]
for x in fruits:
  print(x)
#The for loop does not require an indexing variable to set beforehand.

#Looping Through a String
#Even strings are iterable objects, they contain a sequence of characters:

#Example: Loop through the letters in the word "banana"
for x in "banana":
  print(x)

#The break Statement
#With the break statement we can stop the loop before it has looped through all the items

#Example: Exit the loop when x is "banana"
fruits = ["apple", "banana", "cherry"]
for x in fruits:
  print(x)
  if x == "banana":
    break

#Example: Exit the loop when x is "banana", but this time the break comes before the print
fruits = ["apple", "banana", "cherry"]
for x in fruits:
  if x == "banana":
    break
  print(x)

#The continue Statement
#With the continue statement we can stop the current iteration of the loop, and continue with the next

#Example: Do not print banana
fruits = ["apple", "banana", "cherry"]
for x in fruits:
  if x == "banana":
    continue
  print(x)

#The range() Function
#To loop through a set of code a specified number of times, we can use the range() function,

#The range() function returns a sequence of numbers, starting from 0 by default, and increments by 1 
#(by default), and ends at a specified number.

#Example: Using the range() function
for x in range(6):
  print(x)

#Note that range(6) is not the values of 0 to 6, but the values 0 to 5.

#The range() function defaults to 0 as a starting value, however it is possible to specify the starting value 
#by adding a parameter: range(2, 6), which means values from 2 to 6 (but not including 6):

#Example:Using the start parameter
for x in range(2, 6):
  print(x)

#The range() function defaults to increment the sequence by 1, however it is possible to specify the increment 
#value by adding a third parameter: range(2, 30, 3):

#Example: Increment the sequence with 3 (default is 1)
for x in range(2, 30, 3):
  print(x)

#Else in For Loop
#The else keyword in a for loop specifies a block of code to be executed when the loop is finished:
#Example: Print all numbers from 0 to 5, and print a message when the loop has ended

for x in range(6):
  print(x)
else:
  print("Finally finished!")

#Note: The else block will NOT be executed if the loop is stopped by a break statement.
#Example: Break the loop when x is 3, and see what happens with the else block
for x in range(6):
  if x == 3: break
  print(x)
else:
  print("Finally finished!")

#Nested Loops: A nested loop is a loop inside a loop.
#The "inner loop" will be executed one time for each iteration of the "outer loop":

#Example: Print each adjective for every fruit
adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
  for y in fruits:
    print(x, y)

#The pass Statement
#for loops cannot be empty, but if you for some reason have a for loop with no content, put in the
#pass statement to avoid getting an error.

#Example
for x in [0, 1, 2]:
  pass

#PYTHON - FUNCTIONS
#A function is a block of code which only runs when it is called.
#A function can return data as a result.
#A function helps avoiding code repetition.

#Creating a Function
#In Python, a function is defined using the def keyword, followed by a function name and parentheses:
#Example
def greet():
  print("Hello from a function")

#This creates a function named my_function that prints "Hello!" when called.
#The code inside the function must be indented. Python uses indentation to define code blocks.

#Calling a Function
#To call a function, write its name followed by parentheses:

#Example
def my_function():
  print("Hello from a function")

my_function()
#OR
def my_function():
  return ("Hello from a function")

print(my_function())

#You can call the same function multiple times:
#Example
def my_function():
  print("Hello from a function")

my_function()
my_function()
my_function()

#Example
def my_function():
  return ("Hello from a function")

print(my_function)   #<function my_function at 0x148208bdaa20>
#This will print the function object, not the result of the function.

#Function Names
#Function names follow the same rules as variable names in Python:

#1. A function name must start with a letter or underscore
#2. A function name can only contain letters, numbers, and underscores
#3. Function names are case-sensitive (myFunction and myfunction are different)
#4. Function names should not be the same as Python keywords (like def or if)
#5. Function names should be descriptive and use lowercase letters with words separated by underscores
#to improve readability (e.g., calculate_sum, print_message).

#Why Use Functions?
#Imagine you need to convert temperatures from Fahrenheit to Celsius several times in your 
#program. Without functions, you would have to write the same calculation code repeatedly:

#Example
#Without functions - repetitive code:
temp1 = 77
celsius1 = (temp1 - 32) * 5 / 9
print(celsius1)

temp2 = 95
celsius2 = (temp2 - 32) * 5 / 9
print(celsius2)

temp3 = 50
celsius3 = (temp3 - 32) * 5 / 9
print(celsius3)

#With functions, you write the code once and reuse it:
#Example
#With functions - reusable code:
def fahrenheit_to_celsius(fahrenheit):
  return (fahrenheit - 32) * 5 / 9

print(fahrenheit_to_celsius(77))
print(fahrenheit_to_celsius(95))
print(fahrenheit_to_celsius(50))

#Return Values
#Functions can send data back to the code that called them using the return statement.
#When a function reaches a return statement, it stops executing and sends the result back:
#Example: A function that returns a value
def get_greeting():
  return "Hello from a function"

message = get_greeting()
print(message)
#You can use the returned value directly:
#Example: Using the return value directly
def get_greeting():
  return "Hello from a function"

print(get_greeting())
#If a function doesn't have a return statement, it returns None by default.

#The pass Statement
#Function definitions cannot be empty. If you need to create a function placeholder without any 
#code, use the pass statement:
#Example
def my_function():
  pass
#The pass statement is often used when developing, allowing you to define the structure first and 
#implement details later.

#PYTHON FUNCTION ARGUMENTS
#Information can be passed into functions as arguments.

#Arguments are specified after the function name, inside the parentheses. You can add 
#as many arguments as you want, just separate them with a comma.

#The following example has a function with one argument (fname). When the function is 
#called, we pass along a first name, which is used inside the function to print the full name:
#Example: A function with one argument:
def my_function(fname):
  print(fname + " Refsnes")

my_function("Emil")
my_function("Tobias")
my_function("Linus")

#Parameters vs Arguments

#The terms parameter and argument can be used for the same thing: information that are passed 
#into a function.

#From a function's perspective:
#1. A parameter is the variable listed inside the parentheses in the function definition.
#2. An argument is the actual value that is sent to the function when it is called.

#Example:
def my_function(name): # name is a parameter
  print("Hello", name)

my_function("Emil") # "Emil" is an argument

#From a caller's perspective:
#1. An argument is the value that is sent to the function when it is called.
#2. A parameter is the variable listed inside the parentheses in the function definition.

#Example: The parameter "fname" is specified in the function definition.
#When the function is called, we pass along the argument "Emil".
def my_function(fname):
  print(fname + " Refsnes")
my_function("Emil")

#NUMBER OF ARGUMENTS
#By default, a function must be called with the correct number of arguments.

#If your function expects 2 arguments, you must call it with exactly 2 arguments.

#Example
#This function expects 2 arguments, and gets 2 arguments:

def my_function(fname, lname):
  print(fname + " " + lname)
my_function("Emil", "Refsnes")

#If you try to call the function with the wrong number of arguments, you will get an error:
#Example: This function expects 2 arguments, but gets only 1
def my_function(fname, lname):
  print(fname + " " + lname)
my_function("Emil")

#DEFAULT PARAMETER VALUES: You can assign default values to parameters. If the function is called without 
#an argument, it uses the default value.
#To avoid errors, you can set a default value for the parameter:
#Example: If we call the function without argument, it uses the default value:
def my_function(fname = "Tobias"):
  print(fname + " Refsnes")
my_function()
my_function("Emil")
my_function("Linus")

#If the function is called with an argument, the default value will be overridden:
#Example: If we call the function with an argument, it uses the given value:
def my_function(fname = "Tobias"):
  print(fname + " Refsnes")
my_function("Emil")

#KEYWORD ARGUMENTS
#You can send arguments with the key = value syntax.
#Example
def my_function(animal, name):
  print("I have a", animal)
  print("My", animal + "'s name is", name)

my_function(animal = "dog", name = "Buddy")

#Example:
def my_function(child3, child2, child1):
  print("The youngest child is " + child3)
my_function(child1 = "Emil", child2 = "Tobias", child3 = "Linus")
#This way the order of the arguments does not matter.
#The phrase 'Keyword Arguments' is often shortened to 'kwargs' in Python documentation.

#POSITIOAL ARGUMENTS
#When you call a function with arguments without using keywords, they are called positional arguments.
#Positional arguments must be in the correct order:
#Example:
def my_function(animal, name):
  print("I have a", animal)
  print("My", animal + "'s name is", name)

my_function("dog", "Buddy")
#The order matters with positional arguments:
#Example: Switching the order changes the result
def my_function(animal, name):
  print("I have a", animal)
  print("My", animal + "'s name is", name)

my_function("Buddy", "dog")

#Mixing Positional and Keyword Arguments
#You can mix positional and keyword arguments in a function call.
#However, positional arguments must come before keyword arguments:
#Example:
def my_function(animal, name, age):
  print("I have a", age, "year old", animal, "named", name)

my_function("dog", name = "Buddy", age = 5)

#PASSING DIFFERENT DATA TYPES
#You can send any data type as an argument to a function (string, number, list, dictionary, etc.).
#The data type will be preserved inside the function:

#Example: Sending a list as an argument
def my_function(fruits):
  for fruit in fruits:
    print(fruit)

my_fruits = ["apple", "banana", "cherry"]
my_function(my_fruits)

#Example: Sending a dictionary as an argument
def my_function(person):
  print("Name:", person["name"])
  print("Age:", person["age"])

my_person = {"name": "Emil", "age": 25}
my_function(my_person)

#RETURN VALUES
#Functions can return values using the return statement:
#Example:
def my_function(x, y):
  return x + y

result = my_function(5, 3)
print(result)

#RETURNING DIFFERENT DATA TYPES
#Functions can return any data type, including lists, tuples, dictionaries, and more.

#Example: A function that returns a list
def my_function():
  return ["apple", "banana", "cherry"]

fruits = my_function()
print(fruits[0])
print(fruits[1])
print(fruits[2])

#Example: A function that returns a tuple
def my_function():
  return (10, 20)

x, y = my_function()
print("x:", x)
print("y:", y)

#POSITIONAL-ONLY ARGUMENTS
#You can specify that a function can have ONLY positional arguments.
#To specify positional-only arguments, add , / after the arguments:
#Example:
def my_function(name, /):
  print("Hello", name)

my_function("Emil")

#Without the , / you are actually allowed to use keyword arguments even if the function 
#expects positional arguments:
#Example:
def my_function(name):
  print("Hello", name)

my_function(name = "Emil")

#With , /, you will get an error if you try to use keyword arguments:
#Example:
def my_function(name, /):
  print("Hello", name)

my_function(name = "Emil")

#Keyword-Only Arguments
#To specify that a function can have only keyword arguments, add *, before the arguments:
#Example
def my_function(*, name):
  print("Hello", name)

my_function(name = "Emil")
#With *,, you will get an error if you try to use positional arguments:

# Example
def my_function(*, name):
  print("Hello", name)

my_function("Emil")

#COMBINING POSITIONAL-ONLY AND KEYWORD-ONLY
#You can combine both argument types in the same function.
#Arguments before / are positional-only, and arguments after * are keyword-only:
#Example:
def my_function(a, b, /, *, c, d):
  return a + b + c + d

result = my_function(5, 10, c = 15, d = 20)
print(result)


#ARBITRARY ARGUMENTS, *args, **kwargs(PYTHON *args and **kwargs)
#By default, a function must be called with the correct number of arguments.
#However, sometimes you may not know how many arguments that will be passed into your function.
#*args and **kwargs allow functions to accept a unknown number of arguments.
 
#Arbitrary Arguments - *args
#If you do not know how many arguments will be passed into your function, add a * before the parameter name.
#This way, the function will receive a tuple of arguments and can access the items accordingly:

#Example: Using *args to accept any number of arguments
def my_function(*kids):
  print("The youngest child is " + kids[2])

my_function("Emil", "Tobias", "Linus")
#The asterisk * before the parameter name *kids
#allows the function to receive an arbitrary number of arguments, which are accessible as a tuple.

#Arbitrary Arguments are often shortened to *args in Python documentation.
#WHAT IS *args?
#The *args parameter allows a function to accept any number of positional arguments.
#Inside the function, args becomes a tuple containing all the passed arguments:

#Example: Accessing individual arguments from *args
def my_function(*args):
  print("Type:", type(args))
  print("First argument:", args[0])
  print("Second argument:", args[1])
  print("All arguments:", args)

my_function("Emil", "Tobias", "Linus")

#Using *args with Regular Arguments
#You can combine regular parameters with *args.
#Regular parameters must come before *args:

#Example:
def my_function(greeting, *names):
  for name in names:
    print(greeting, name)

my_function("Hello", "Emil", "Tobias", "Linus")
#In this example, "Hello" is assigned to greeting, and the rest are collected in names.

#Practical Example with *args
#*args is useful when you want to create flexible functions:

#Example: A function that calculates the sum of any number of values
def my_function(*numbers):
  total = 0
  for num in numbers:
    total += num
  return total

print(my_function(1, 2, 3))
print(my_function(10, 20, 30, 40))
print(my_function(5))
#OR
def my_function(*numbers):
    return sum(numbers)

#Example: Finding the maximum value
def my_function(*numbers):
  if len(numbers) == 0:
    return None
  max_num = numbers[0]
  for num in numbers:
    if num > max_num:
      max_num = num
  return max_num

print(my_function(3, 7, 2, 9, 1))

#Arbitrary Keyword Arguments - **kwargs
#If you do not know how many keyword arguments will be passed into your function, add two asterisks 
#** before the parameter name.
#This way, the function will receive a dictionary of arguments and can access the items accordingly:

#Example: Using **kwargs to accept any number of keyword arguments
def my_function(**kid):
  print("His last name is " + kid["lname"])

my_function(fname = "Tobias", lname = "Refsnes")

#Arbitrary Keyword Arguments are often shortened to **kwargs in Python documentation.
#WHAT IS **kwargs?
#The **kwargs parameter allows a function to accept any number of keyword arguments.
#Inside the function, kwargs becomes a dictionary containing all the keyword arguments:

#Example: Accessing values from **kwargs
def my_function(**myvar):
  print("Type:", type(myvar))
  print("Name:", myvar["name"])
  print("Age:", myvar["age"])
  print("All data:", myvar)

my_function(name = "Tobias", age = 30, city = "Bergen")

#Using **kwargs with Regular Arguments
#You can combine regular parameters with **kwargs.
#Regular parameters must come before **kwargs:

#Example
def my_function(username, **details):
  print("Username:", username)
  print("Additional details:")
  for key, value in details.items():
    print(" ", key + ":", value)

my_function("emil123", age = 25, city = "Oslo", hobby = "coding")

#Combining *args and **kwargs
#You can use both *args and **kwargs in the same function.

#The order must be:
#1. regular parameters
#2. *args
#3. **kwargs

#Example
def my_function(title, *args, **kwargs):
  print("Title:", title)
  print("Positional arguments:", args)
  print("Keyword arguments:", kwargs)

my_function("User Info", "Emil", "Tobias", age = 25, city = "Oslo")


#Unpacking Arguments
#The * and ** operators can also be used when calling functions to unpack (expand) a list or dictionary 
#into separate arguments.

#Unpacking Lists with *
#If you have values stored in a list, you can use * to unpack them into individual arguments:

#Example: Using * to unpack a list into arguments

def my_function(a, b, c):
  return a + b + c

numbers = [1, 2, 3]
result = my_function(*numbers) # Same as: my_function(1, 2, 3)
print(result)

#Unpacking Dictionaries with **
#If you have keyword arguments stored in a dictionary, you can use ** to unpack them:

#Example: Using ** to unpack a dictionary into keyword arguments
def my_function(fname, lname):
  print("Hello", fname, lname)

person = {"fname": "Emil", "lname": "Refsnes"}
my_function(**person) # Same as: my_function(fname="Emil", lname="Refsnes")
#Remember: Use * and ** in function definitions to collect arguments, and use them in function calls to 
#unpack arguments.

#PYTHON SCOPE
#A variable is only available from inside the region it is created. This is called scope.

#Local Scope
#A variable created inside a function belongs to the local scope of that function, and can only be used 
#inside that function.

#Example: A variable created inside a function is available inside that function
def myfunc():
  x = 300
  print(x)

myfunc()

#Function Inside Function
#As explained in the example above, the variable x is not available outside the function, but it is 
#available for any function inside the function:
#Example: The local variable can be accessed from a function within the function
def myfunc():
  x = 300
  def myinnerfunc():
    print(x)
  myinnerfunc()

myfunc()

#Global Scope
#A variable created in the main body of the Python code is a global variable and belongs to the global scope.
#Global variables are available from within any scope, global and local.
#Example: A variable created outside of a function is global and can be used by anyone
x = 300

def myfunc():
  print(x)

myfunc()

print(x)

#Also, global variables can be accessed inside a function:
#Example: To make a change to a global variable inside a function, refer to the variable by using the global 
#keyword
x = 300
def myfunc():
  global x
  x = 200
myfunc()    #Without calling the function, the value of x will remain 300

print(x)

#Naming variables
#If you operate with the same variable name inside and outside of a function, Python will treat them as 
#two separate variables, one available in the global scope (outside the function) and one available in the
#local scope (inside the function):

#Example: The function will print the local x, and then the code will print the global x

x = 300

def myfunc():
  x = 200
  print(x)

myfunc()

print(x)

#The global Keyword 
#If you need to create a global variable, but are stuck in the local scope, you can use the global keyword.
#The global keyword makes the variable global.

#Example: If you use the global keyword, the variable belongs to the global scope
def myfunc():
  global x
  x = 300

myfunc()

print(x)

#Also, use the global keyword if you want to make a change to a global variable inside a function.

#Example
#To change the value of a global variable inside a function, refer to the variable by using the global keyword:
x = 300  #IF THIS IS REMOVED ALONGSIDE THE GLOBAL KEYWORD, AN ERROR WILL OCCUR BECAUSE X WILL NOT BE DEFINED

def myfunc():
  global x    #IF THIS LINE IS REMOVED, THE VALUE OF x WILL REMAIN 300
  x = 200

myfunc()

print(x)

#NONLOCAL KEYWORD
#The nonlocal keyword is used to work with variables inside nested functions.
#The nonlocal keyword makes the variable belong to the outer function.

#Example: If you use the nonlocal keyword, the variable will belong to the outer function
def myfunc1():
  x = "Jane"
  def myfunc2():
    nonlocal x
    x = "hello"
  myfunc2()
  return x

print(myfunc1())    #OUTPUT: hello

#Without the nonlocal statement, the variable x would be local to myfunc2(), and the output would be Jane.
def myfunc1():
  x = "Jane"
  def myfunc2():
    x = "hello"
  myfunc2()
  return x
print(myfunc1())    #OUTPUT: Jane

#The LEGB Rule
#Python follows the LEGB rule when looking up variable names, and searches for them in this order:

#1. Local - Inside the current function
#2. Enclosing - Inside enclosing functions (from inner to outer)
#3. Global - At the top level of the module
#4. Built-in - In Python's built-in namespace

#Example: Understanding the LEGB rule
x = "global"

def outer():
  x = "enclosing"
  def inner():
    x = "local"
    print("Inner:", x)
  inner()
  print("Outer:", x)

outer()
print("Global:", x)

#PYTHON DECORATORS
#Decorators let you add extra behavior to a function, without changing the function's code.
#A decorator is a function that takes another function as input and returns a new function.

#BASIC DECORATOR
#Define the decorator first, then apply it with @decorator_name above the function.
#Example: A basic decorator that uppercases the return value of the decorated function.

def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Hello Sally"

print(myfunction())
#By placing @changecase directly above the function definition, the function myfunction is being "decorated" 
#with the changecase function.
#The function changecase is the decorator.
#The function myfunction is the function that gets decorated.

#MULTIPLE DECORATOR CALLS
#A decorator can be called multiple times. Just place the decorator above the function you want to decorate.

#Example: Using the @changecase decorator on two functions

def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Hello Sally"

@changecase
def otherfunction():
  return "I am speed!"

print(myfunction())
print(otherfunction())

#ARGUMENTS IN DECORATED FUNCTIONS
#Functions that requires arguments can also be decorated, just make sure you pass the arguments to the wrapper 
#function

#Example: Functions with arguments can also be decorated
def changecase(func):
  def myinner(x):
    return func(x).upper()
  return myinner

@changecase
def myfunction(nam):
  return "Hello " + nam

print(myfunction("John"))

#*args and **kwargs
#Sometimes the decorator function has no control over the arguments passed from decorated function, to solve
#this problem, add (*args, **kwargs) to the wrapper function, this way the wrapper function can accept any 
#number, and any type of arguments, and pass them to the decorated function.

#Example: Secure the function with *args and **kwargs arguments
def changecase(func):
  def myinner(*args, **kwargs):
    return func(*args, **kwargs).upper()
  return myinner

@changecase
def myfunction(nam):
  return "Hello " + nam

print(myfunction("John"))

#DECORATORS WITH ARGUMENTS
#Decorators can accept their own arguments by adding another wrapper level.
#Example
#A decorator factory that takes an argument and transforms the casing based on the argument value.

def changecase(n):
  def changecase(func):
    def myinner():
      if n == 1:
        a = func().lower()
      else:
        a = func().upper()
      return a
    return myinner
  return changecase

@changecase(1)
def myfunction():
  return "Hello Linus"

print(myfunction())

#MULTIPLE DECORATORS
#You can use multiple decorators on one function.
#This is done by placing the decorator calls on top of each other.
#Decorators are called in the reverse order, starting with the one closest to the function.

#Example: One decorator for upper case, and one for adding a greeting
def changecase(func):
  def myinner():
    return func().upper()
  return myinner

def addgreeting(func):
  def myinner():
    return "Hello " + func() + " Have a good day!"
  return myinner

@changecase
@addgreeting
def myfunction():
  return "Tobias"

print(myfunction())

#PRESERVING FUNCTION METADATA
#Functions in Python has metadata that can be accessed using the __name__ and __doc__ attributes.

#Example: Normally, a function's name can be returned with the __name__ attribute

def myfunction():
  return "Have a great day!"

print(myfunction.__name__)

#But, when a function is decorated, the metadata of the original function is lost.
#Example: Try returning the name from a decorated function and you will not get the same result
def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Have a great day!"

print(myfunction.__name__)

#To fix this, Python has a built-in function called functools.wraps that can be used to preserve the original 
#function's name and docstring.

#Example: Import functools.wraps to preserve the original function name and docstring

import functools

def changecase(func):
  @functools.wraps(func)
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Have a great day!"

print(myfunction.__name__)

#PYTHON LAMBDA FUNCTIONS
#A lambda function is a small anonymous function.
#A lambda function can take any number of arguments, but can only have one expression.

#Syntax:
#lambda arguments: expression

#The expression is executed and the result is returned:
#Example: Add 10 to argument a, and return the result

x = lambda a : a + 10
print(x(5))

#Lambda functions can take any number of arguments:
#Example: Multiply argument a with argument b and return the result

x = lambda a, b : a * b
print(x(5, 6))

#Example: Summarize argument a, b, and c and return the result
x = lambda a, b, c : a + b + c
print(x(5, 6, 2))

#Why Use Lambda Functions?
#The power of lambda is better shown when you use them as an anonymous function inside another function.

#Say you have a function definition that takes one argument, and that argument will be multiplied with an
#unknown number:
def myfunc(n):
  return lambda a : a * n

#Use that function definition to make a function that always doubles the number you send in:
#Example:
def myfunc(n):
  return lambda a : a * n

mydoubler = myfunc(2)

print(mydoubler(11))

#Or, use the same function definition to make a function that always triples the number you send in:

#Example
def myfunc(n):
  return lambda a : a * n

mytripler = myfunc(3)

print(mytripler(11))

#Or, use the same function definition to make both functions, in the same program
#Example:
def myfunc(n):
  return lambda a : a * n

mydoubler = myfunc(2)
mytripler = myfunc(3)

print(mydoubler(11))
print(mytripler(11))

#Use lambda functions when an anonymous function is required for a short period of time.

#LAMBDA FUNCTIONS WITH BUILT-IN FUNCTIONS
#Lambda functions are commonly used with built-in functions like map(), filter(), and sorted().

#Using Lambda with map()
#The map() function applies a function to every item in an iterable:

#Example: Double all numbers in a list
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)

#Using Lambda with filter()
#The filter() function creates a list of items for which a function returns True:

#Example: Filter out even numbers from a list
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(odd_numbers)

#Using Lambda with sorted()
#The sorted() function can use a lambda as a key for custom sorting:
 
#Example: Sort a list of tuples by the second element
students = [("Emil", 25), ("Tobias", 22), ("Linus", 28)]
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)

#PYTHON RECURSION
#Recursion is when a function calls itself.

#Recursion is a common mathematical and programming concept. It means that a function calls itself. This has the 
#benefit of meaning that you can loop through data to reach a result.

#The developer should be very careful with recursion as it can be quite easy to slip into writing a function 
#which never terminates, or one that uses excess amounts of memory or processor power. However, when written 
#correctly recursion can be a very efficient and mathematically-elegant approach to programming.

#Example: A simple recursive function that counts down from 5
def countdown(n):
  if n <= 0:
    print("Done!")
  else:
    print(n)
    countdown(n - 1)

countdown(5)

#Base Case and Recursive Case
#Every recursive function must have two parts:

#A base case - A condition that stops the recursion
#A recursive case - The function calling itself with a modified argument
#Without a base case, the function would call itself forever, causing a stack overflow error.

#Example: Identifying base case and recursive case
def factorial(n):
  # Base case
  if n == 0 or n == 1:
    return 1
  # Recursive case
  else:
    return n * factorial(n - 1)

print(factorial(5))

#The base case is crucial. Always make sure your recursive function has a condition that will eventually be met.

#Example: A faulty recursive function without a base case
def infinite_recursion():
  print("This function calls itself forever!")
  infinite_recursion()
#infinite_recursion()  # Uncommenting this line will cause a stack overflow error

#Tail Recursion
#In some programming languages, tail recursion can be optimized to prevent stack overflow.
#However, Python does not optimize for tail recursion, so deep recursion can still lead to stack overflow errors.
#Example: A tail-recursive function (not optimized in Python)
def tail_recursive_factorial(n, accumulator=1):
  if n == 0 or n == 1:
    return accumulator
  else:
    return tail_recursive_factorial(n - 1, n * accumulator)
print(tail_recursive_factorial(5))

#FIBONACCI SEQUENCE
#The Fibonacci sequence is a classic example where each number is the sum of the two preceding ones. 
# The sequence starts with 0 and 1:

#0, 1, 1, 2, 3, 5, 8, 13, ...
#The sequence continues indefinitely, with each number being the sum of the two preceding ones.

#We can use recursion to find a specific number in the sequence:

#Example: Find the 7th number in the Fibonacci sequence
def fibonacci(n):
  if n <= 1:
    return n
  else:
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(7))

#RECURSION WITH LISTS
#Recursion can be used to process lists by handling one element at a time:

#Example: Calculate the sum of all elements in a list
def sum_list(numbers):
  if len(numbers) == 0:
    return 0
  else:
    return numbers[0] + sum_list(numbers[1:])

my_list = [1, 2, 3, 4, 5]
print(sum_list(my_list))

#Example: Find the maximum value in a list
def find_max(numbers):
  if len(numbers) == 1:
    return numbers[0]
  else:
    max_of_rest = find_max(numbers[1:])
    return numbers[0] if numbers[0] > max_of_rest else max_of_rest

my_list = [3, 7, 2, 9, 1]
print(find_max(my_list))

#RECURSION DEPTH LIMIT
#Python has a limit on how deep recursion can go. The default limit is usually around 1000 recursive calls.

#Example: Check the recursion limit
import sys
print(sys.getrecursionlimit())
#You can set a new recursion limit using sys.setrecursionlimit(), but be cautious as setting it too high
#can lead to crashes.
#If you need deeper recursion, you can increase the limit, but be careful as this can cause crashes:

#Example
import sys
sys.setrecursionlimit(2000)
print(sys.getrecursionlimit())
#However, it's generally better to refactor your code to avoid deep recursion when possible.
#Increasing the recursion limit should be done with caution. For very deep recursion, consider using iteration
#instead.

#ITERATIVE VS RECURSIVE APPROACHES
#Many problems can be solved using either iterative or recursive approaches.
#Example: Calculate factorial using iteration
def iterative_factorial(n):
  result = 1
  for i in range(2, n + 1):
    result *= i
  return result
print(iterative_factorial(5))
#Example: Calculate factorial using recursion
def recursive_factorial(n):
  if n == 0 or n == 1:
    return 1
  else:
    return n * recursive_factorial(n - 1)
print(recursive_factorial(5))

#PYTHON GENERATORS
#Generators are functions that can pause and resume their execution.

#When a generator function is called, it returns a generator object, which is an iterator.

#The code inside the function is not executed yet, it is only compiled. The function only executes when you 
#iterate over the generator.

#Example: A simple generator function
def my_generator():
  yield 1
  yield 2
  yield 3

for value in my_generator():
  print(value)

#Generators allow you to iterate over data without storing the entire dataset in memory.
#Instead of using return, generators use the yield keyword.

#THE YIELD KEYWORD
#The yield keyword is what makes a function a generator.
#When yield is encountered, the function's state is saved, and the value is returned. The next time the generator 
#is called, it continues from where it left off.

#Example: Generator that yields numbers
def count_up_to(n):
  count = 1
  while count <= n:
    yield count
    count += 1

for num in count_up_to(5):
  print(num)

#GENERATOR SAVES MEMORY
#Generators are memory-efficient because they generate values on-the-fly instead of storing everything in memory.

#For large datasets, generators save memory:

#Example: Generator for large sequences
def large_sequence(n):
  for i in range(n):
    yield i

# This doesn't create a million numbers in memory
gen = large_sequence(1000000)
print(next(gen))
print(next(gen))
print(next(gen))

#USING next() WITH GENERATORS
#You can manually iterate through a generator using the next() function:

#Example
def simple_gen():
  yield "Emil"
  yield "Tobias"
  yield "Linus"

gen = simple_gen()
print(next(gen))
print(next(gen))
print(next(gen))

#When there are no more values to yield, the generator raises a StopIteration exception:

#Example
def simple_gen():
  yield 1   #int datatype
  yield 2

gen = simple_gen()
print(next(gen))
print(next(gen))
print(next(gen)) # This will raise StopIteration

#GENERATOR EXPRESSIONS
#Similar to list comprehensions, you can create generators using generator expressions with parentheses 
#instead of square brackets:

#Example: List comprehension vs generator expression

# List comprehension - creates a list
list_comp = [x * x for x in range(5)]
print(list_comp)

# Generator expression - creates a generator
gen_exp = (x * x for x in range(5))
print(gen_exp)
print(list(gen_exp))

#Example: Calculate sum of squares without creating a list
total = sum(x * x for x in range(10))
print(total)

#FIBONACCI SEQUENCE GENERATOR
#Generators can be used to create the Fibonacci sequence.

#It can continue generating values indefinitely, without running out of memory:

#Example: Generate 100 Fibonacci numbers

def fibonacci():
  a, b = 0, 1
  while True:
    yield a
    a, b = b, a + b

# Get first 100 Fibonacci numbers
gen = fibonacci()
for _ in range(100):
  print(next(gen))

#GENERATOR METHODS

#The throw() method allows you to raise an exception inside the generator.
#Example: Using throw() with a generator
def error_handling():
  try:
    yield
  except ValueError:
    print("Caught a ValueError!")
gen = error_handling()
next(gen)  # Prime the generator
gen.throw(ValueError)
#Generators are powerful tools for creating iterators in Python, allowing for efficient data processing and
#memory management.

#Generators have special methods for advanced control:

#send() Method
#The send() method allows you to send a value to the generator:

#Example
def echo_generator():
  while True:
    received = yield
    print("Received:", received)

gen = echo_generator()
next(gen) # Prime the generator
gen.send("Hello")
gen.send("World")

#close() Method
#The close() method stops the generator and raises a GeneratorExit exception inside the generator
 
#Example
def my_gen():
  try:
    yield 1
    yield 2
    yield 3
  finally:
    print("Generator closed")

gen = my_gen()
print(next(gen))
gen.close()

