#1Excercise Level 1

#2 Write a python comment saying 'Day 2: 30 Days of python programming'
print("Day 2: 30 Days of python programming")

#3 Declare a first name variable and assign a value to it
first_name = "rahul"

#4 Declare a last name variable and assign a value to it
last_name = "Kaushik"

#5 Declare a full name variable and assign a value to it
full_name = first_name + " " + last_name

#6 Declare a country variable and assign a value to it
country = "india"

#7 Declare a city variable and assign a value to it
city = "delhi"

#8 Declare an age variable and assign a value to it
age = 23

#9 Declare a year variable and assign a value to it
year = 1989

#10 Declare a variable is_married and assign a value to it
is_married = True

#11 Declare a variable is_true and assign a value to it
is_true = True

#12 Declare a variable is_light_on and assign a value to it
is_light_on = False

#13 Declare multiple variable on one line
first_name , last_name , country, age = "rahul", "kaushik", "india", 23


#Exercises: Level 2
#1 Check the data type of all your variables using type() built-in function
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))

#2Using the len() built-in function, find the length of your first name
print("length of first_name is :", len(first_name))

#3 Compare the length of your first name and your last name
if len(first_name) > len(last_name):
    print("first name is loneger than the last name")
elif len(first_name) < len(last_name):
    print("last name is longer than the first name")
else:
    print("first name and last name are of equal length")

#4 Declare 5 as num_one and 4 as num_two
num_one = 5
num_two = 4

#5 Add num_one and num_two and assign the value to a variable total
total = num_one + num_two

#6 Subtract num_two from num_one and assign the value to a variable diff
diff = num_two - num_one

#7 Multiply num_two and num_one and assign the value to a variable product
product = num_one * num_two

#8 Divide num_one by num_two and assign the value to a variable division
division = num_one/num_two

#9 Use modulus division to find num_two divided by num_one and assign the value to a variable remainder
rmainder = num_two % num_one

#10 Calculate num_one to the power of num_two and assign the value to a variable exp
exp = num_one ** num_two

#11 Find floor division of num_one by num_two and assign the value to a variable floor_division
floor_division = num_one // num_two

#12 The radius of a circle is 30 meters.
#Calculate the area of a circle and assign the value to a variable name of area_of_circle
radius = 30
area_of_circle = 3.14 * radius ** 2

#Calculate the circumference of a circle and assign the value to a variable name of circum_of_circle
circum_of_circle = 2 * 3.14 * radius

#Take radius as user input and calculate the area.
print("calculate the area of the circle:")
r=input("Enter the Radius of the circle:")
area_of_circle = 3.14 * int(r) ** 2

#13Use the built-in input function to get first name, last name, country and age from a user and store the value to their corresponding variable names
first_name = input("Enetr your First name: ")
last_name = input("Enter your Last name: ")
country = input("Enter your country: ")
age = input("Enter your age: ")
