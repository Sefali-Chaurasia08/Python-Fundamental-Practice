# Conditional statement in python 
#  1. if statement
#  if condition use for only true condition--
a = 200
b = 100
if b < a:
    print("b is less than a")

age = 26
if age > 19:
    print("you are an adult")
# # bychance
age = int(input("Enter your age: "))
if age > 19:
    print("you are an adult")

# 2. if-else statement-
# else statement handle only false condition
age = int(input("Enter your age: "))
if age > 20:
    print("you are an adult")
else:
    print("you are not an adult")


tem = 30
if tem > 31:
    print("it is cool day")
else:
    print("it is hot day")

# 3. if-elif-else statement-
        # multiple condition--
marks = int(input("Enter your marks-100: "))

if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
else: 
    print("Grade: B")

#ex.
marks = 40 

if marks >= 50:
    print("Pass")
    print("Congratulations")
else:
    print("Fail")
    print("Try again")

# 4. Nested if-else statement-
# if-else inside if-else
# multiple condition depend on each other

# Q1. positive, negative and zero. positive- even\odd
number = int(input("Enter your number: "))

if number > 0:   #  checking positive number
    if number % 2 == 0:
        print("Even number")
    else:
        print("Odd number")
else:
    if number == 0:
        print("this is zero")
    else:
        print("this is negative number" )

# 5. conditional expressions (ternary operator)-

age = 16
status = "Ready for vote" if age >= 18 else "Ready not for vote"
print(status)


