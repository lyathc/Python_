#For the lessons here i use w3schools.com/python


#python —version (to check if python is installed)
#import sys
#print(sys.version) : to check the version of the editor
#python (to open the python cli)
#exit() (to exit the python cli)
#data types such as int, float, str, bool, list, tuple.
#to use list, we use []
#to use tuple, we use ()
#to check the data types we use print(type(variable_name))
#to use uppercase for a varriable value, we use .upper() behind the value of the variable or .lower() to use lowercase for a variable value.
#input() to let the user input value for the variable.

#python syntax (),=,>,<,>=,<=

#Python indentation
if 5>2:
    print("Five is greater than two!")

#if we dont use indentation at the print() statement, we will get an error message

#python variables
x = "hello"
y = "world"
# The x and y is the variables
# The "hello" and "world" is the values of the variables

# is use for comments

#Statements
#print("This is a statement")
#output is This is a statement"
#if we want to create multiple statements in one line we use ;
#print("This");print("is");print("a");print("statement")


#print without a new line
print("hello", end=" ")
print("world")

#print numbers
a = 10
b = 20
#print(a*b)
#print(a+b)

#Mixing texts and numbers
print("Hello, I'm", a , "years old")

#Multiline comments
# can be use as a normal comment
"""
THis is
a 
comment
"""

#Variables
a = 10          #This is an int
b = "Hi"        #This is a string
c = 10.1        #This is a float
d = False       #This is a bool

#print(type(a))     output = <int>
#print(type(b))     output = <str>
#print(type(c))     output = <float>
#print(type(d))     output = <bool>

#converting the types
a = str(10)      #This is a string
c = float(10)      #This is a float  output = 10.0 instead of 10

#print(type(a))     output = <str>
#print(type(c))     output = <float>


#Single or Double quotes
#"" and '' is the same


#Case sensitive
# a is different from A
# so A will not overwrite a
#a = "Dog"
#A = "Cat"
#print(A)  outpput = Cat

#Rules of python variables
#cannot start with a number  ex:                        2Hello = hello
#cannot contain a space between the words               2 Hello = hello
#canot contain - (subtract) between the word            2-Hello = hello


#techniques to make a readable variable name
#Camel Case: sanLyathC
#Pascal case: SanLyathC
#snake case: san_lyath_c

#multiple values to multiple variables
#a,b,c = "html","css","javascript"
#print(a)   output = html
#print(b)   output = css
#print(c)   output = javascript


#One value to muliple variables
#a = b = c = "html"
#print(a)   output = html
#print(b)   output = html
#print(c)   output = html


#Global variables
#type1:
a = 1
def xfunc():
    print("a is equals to",a)
xfunc()

#type2
b = 2
def x2fun():
    b = 3
    print("B equals to",b)
x2fun()

print("B eqq to",b)

#Global Keywords
#type3
c = 3
def x3fun():
    global c
    c = 4
    print("c is equals to", c)
x3fun()

#Setting the data types
x = 35e3
y = 12E4
z = -87.7e100

print(type(x))
print(type(y))
print(type(z))


#Defining the functions
def hello():
    print("Hello, World")
hello()

#Python Numbers
x = 1           #int
xx = 1.1        #float

print(type(x))
print(type(xx))

#Every number without decimal, even if its negative, its still an integer
x = -10
y = 199282828

print(type(x))
print(type(y))


#Every number containing one or more decimal is a float "Floating point number", or including e to indicate the power of 10.
x = 94.283e3          
y = -93874.844

print(type(x))
print(type(y))


#check J back

#Random Numbers
import random
print(random.randrange(1,100))

"""
Python Strings
Multiline strings
"""
a = """
This is a multiline
string, yes 
indeed. """

print(a)


#String arrays, The first letter count as 0
a = "Banana"
print(a[1])


#looping through the strings
for x in "mango":
  print(x)

#String length : len()
a = "banana"
print(len(a))

#Check string, if the string we about to find in the value of the variable are true, the result is true, if not False.
a = "New year 2027 is coming"
print("2027" in a)

#if statement
a = "apple pie"
if "banana" in a:                       #"banana" is not in "apple pie"
    print("I love apple pie")           #This print if the condition is true.
else:                                   
    print("I dont love apple pie")      #This print when the condition is false.


#Not statement
c = "white cat"
print("dog" not in c)          #This will print true, because "dog" is not in c

#if not statement
p = "pineapple pizza"
d = "pizza"                       
if d not in p:                  #"pizza" is in p, so nothing will print.
    print(d, "is not in",p)     #This runs only when d is not in p.

#Slicing 
b = "banana"        #Note: The first character has index 0. 
print(b[0:3])       #Note: 3 - 0 = 3 so we get ban

c = "remoteoperator!"     #8 - 2 = 6 this will print moteop 
print(c[2:8])                        

d = "pythons"
print(d[3:5])

e = "nothing"
print(e[2:6])

#Slicing from the start x[x:x]
a = "razer"         #This will print "raz"
print(a[:3])

b = "geminineon"    #This will print "gemini"
print(b[:6])


#Slicing to the end
a = "chatgpt"       #This will print "atgpt"
print(a[2:])

b = "claude code"    #This will print "e code"
print(b[5:])


#Negative indexing
a = "hello,world"
print(a[-5:-1])

#Upper case
a = "python"
print(a.upper())

#Lower case
b = "java"
print(b.lower())

#Remove whitespaces
c = "hello hello hello world"
print(c.strip())

#Replace strings
d = "hello1"
print(d.replace("1","5"))

#Split strings
a = "microsoft, word"
print(a.split(","))

#String Concatenation
#To concatenate, or combine, two strings you can use the + operator.


#Merge variable a with b into c
a = "hello"
b = "world"
c = a + b   

print(c)    #output = helloworld


#Add space between the a and b, we use " "
a = "hello"
b = "world"
c = a + " " + b         #" " = space , "" = no space

print(c)    #output = hello world


#Python format strings

#string format
age = str(28)
txt = "My name is John, I am " + age

print(txt)
#We cannot combine string + int, we need to convert the int into a string using str() function.
#Now learning about Format string (F-strings)

#F-strings
age = 28
txt = f"my name is John, I am {age}"   

print(txt)

#Add a placeholder for the price variable:
price = 59
txt = f"The price is {price} dollars"
txt2 = f"The price is {price:.2f} dollars"      #.2f is 2 decimals
print(txt)
print(txt2)

#Math in the placeholder
txt = f"The price is {5 * 5} dollars"
print(txt)

