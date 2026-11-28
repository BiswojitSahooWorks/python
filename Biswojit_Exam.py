# ============================================================
# PYTHON PRACTICAL EXAM: 15 QUESTIONS
# Topic: str, int, float, bool, set, list, and print()
# Name: __________________________  Date: _______________
# ============================================================
# INSTRUCTIONS:
# 1. Write your Python code directly BELOW each question.
# 2. Use ONLY strings, integers, floats, booleans, sets, lists,
#    variables, simple operations, and print().
# 3. Do NOT use input(), loops, if/else, functions, dictionaries,
#    tuples, or any other topics.
# 4. Do not delete the questions. Complete all 15.
# ============================================================


# QUESTION 1: STRING
# Create a string variable called student_name with your name.
# Print the variable using print().

student_name = "Biswojit"
print(student_name)




# QUESTION 2: STRING
# Store your first name and last name in two string variables.
# Print your full name with one space between the names.

first_name = "Biswojit"
last_name = "Sahoo"
print(first_name,last_name)


# QUESTION 3: STRING
# Create a string variable with the value "Python".
# Print its first character and its last character separately.

language = "Python"
print(language)
print(language[0])
print(language[5])


# QUESTION 4: INTEGER (int)
# Create two integer variables with values 25 and 15.
# Print their sum.

x = 25
y = 15
z = x + y
print("x =",x)
print("y =",y)
print("X+Y =",z)


# QUESTION 5: INTEGER (int)
# Store 12 in one integer variable and 8 in another.
# Print their product and their difference.
a = 12
b = 8
product = a * b
difference = a - b
print("a = ",a)
print("b =",b)
print("product = ",product)
print("difference = ",difference)




# QUESTION 6: INTEGER (int)
# Create an integer variable with value 17.
# Print the result of dividing it by 5 using //.
# Print the remainder using %.

int_x = 17
print(int_x // 5)
print(int_x % 5)


# QUESTION 7: FLOAT
# Create two float variables with values 12.5 and 7.25.
# Print their sum and their difference.

X = 12.5
Y = 7.25
print(X + Y)
print(X - Y)



# QUESTION 8: FLOAT
# Store a rectangle's length as 8.5 and width as 4.0.
# Calculate and print its area.

length = 8.5
width = 4.0
area = length * width
print (area)

# QUESTION 9: BOOLEAN (bool)
# Create one boolean variable with True and another with False.
# Print both variables separately.

is_x = True
is_y = False
print(is_x)
print(is_y)



# QUESTION 10: BOOLEAN (bool)
# Store 20 and 30 in two integer variables.
# Print the boolean results of these comparisons:
# Is the first number greater than the second?
# Are the two numbers equal?

x = 20
y = 30
print(x > y)
print(x == y)



# QUESTION 11: LIST
# Create a list containing five integer marks: 70, 80, 90, 85, 95.
# Print the entire list.
x = [70,80,90,85,95]
print(x)


# QUESTION 12: LIST
# Create a list of four fruit names (strings).
# Print the first fruit and the last fruit separately.

fruit = ["apple","orange","mango","banana"]
print(fruit[0])
print(fruit[3])



# QUESTION 13: SET
# Create a set with the integer values 10, 20, 30, and 40.
# Print the set. (The order of set items can vary.)
x = {10,20,30,40}
print(x)



# QUESTION 14: SET
# Create set_a = {1, 2, 3, 4} and set_b = {3, 4, 5, 6}.
# Print the union of the two sets using |.
# Print the intersection of the two sets using &.
set_a = {1,2,3,4}
set_b = {3,4,5,6}
print(set_a | set_b)
print(set_a & set_b)



# QUESTION 15: ALL SIX DATA TYPES
# Create SIX variables:
# - a string for a student's name
# - an integer for their age
# - a float for their height
# - a boolean for whether they are enrolled
# - a list of three subject names
# - a set of three unique skill names
# Print all six variables, one per line, using print().
student_name = "Biswojit"
age = 23
height = 5.11
is_enrolled = True
subject = ["Python","SQL","Excel"]
skill = {"Communication", "Teamwork", "Leadership"}

print("student_name = ",student_name)
print("age = ",age)
print("height = ",height)
print("is_enrolled = ",is_enrolled)
print("subject = ",subject)
print("skill = ",skill)






# ======================= END OF EXAM ========================
