# Datatypes in python---
a = 3  
b = 3
print(a+b)
print(type(a))   # data type is integer

c = "3"     
d = "3"
print(c+d)
print(type(c))   # data type is string

# Basic datatypes in python----
1. # Numeric
a1 = 1     # int
a2 = 2.3    # float
print(type(a1))
print(type(a2))
a3 = complex(5,6)   # complex
print(type(a3))

2. # sequence
b1 = "Harshita"   #string
b2 = [4,45,23,67,"Khushi"]    #list
print(type(b1))
print(type(b2))
b3 = (4,45,23,67,"Khushi")    #tuple
print(type(b3))

3. #  Dicionary
c1 = {"name" : "Harshita", "age" : "22", "city" : "Surat"}
print(c1)
print(type(c1))  # dict

4. # Set
my_set = {1,23,45,51,"Khushi"}
print(my_set)
print(type(my_set))   # bool 

5. # Boolean
boolc = True
boold  = False
print(type(boolc))  # bool 

6. # Binary
byte1 = b"Harshita"
print(byte1)
print(type(byte1))


name = "Sefali"
age = 22
city = "Fatehpur"
print("My name is", name, "from", city, "and i am", age , "years old")