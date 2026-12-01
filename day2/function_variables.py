print(len("Hello World"))  # 11
print(type(len("Hello World")))  # <class 'int'>

a=10
b = str(a)
print(b)
print(type(b))

int("10")
print(type(int("10")))  # <class 'int'>

print(float(10))

input("Enter your name: ")

print(help('keywords'))

#Variables in Python
first_name = "John"
last_name = "Doe"
country = "USA"
city = "New York"
age = 30
is_married = False
skills =  ["Python", "Javascript", "c++"]
person_info = {
    "first_name" : "John",
    "last_name" :"Doe",
    "country" : "USA",
    "city" : "New York",
    "age" : 30,
    "is_married" : False,
    "skills" : ["Python", "Javascript", "c++"]
}


print("first_name:", first_name)
print("last_name:", last_name)
print("country:", country)
print("city:", city)
print("age:", age)
print("is_married:", is_married)
print("skills:", skills)
print("person_info:", person_info)


#Multiple variables can also be declared in one line:
first_name, last_name, country, age, is_married = "John", "Doe", "USA", 30, False
print(first_name, last_name, country, age, is_married)

print("*******************************************************************")
#Casting
#int to float
num_int = 10
print(type(num_int))  # <class 'int'>
num_float = float(num_int)
print(type(num_float))  # <class 'float'>

print("*******************************************************************")
# float to int
print("convert float to int")
num_float = 10.5
print(type(num_float))  # <class 'float'>
num_int = int(num_float)
print(type(num_int))  # <class 'int'>

print("*******************************************************************")
# int to str
num_int = 10
print(num_int, type(num_int))  # 10 <class 'int'>
num_str = str(num_int)
print(num_str)

print("*******************************************************************")
# str to int or float
num_str = '10.6'
num_float = float(num_str) # Convert the string to a float first
num_int = int(num_float) # Then convert the float to an integer
#print('num_int:', int(num_str)) # ✗ ValueError — it won't parse the decimal. int() on a string → the string must look like a whole number, with no decimal point at all:
print('num_int:', num_int)  # 10
print("num_float:", float(num_str))  # 10.6

print("*******************************************************************")
# str to list
first_name = "John"
print(first_name)
first_name_to_List= list(first_name)
print(first_name_to_List)  # ['J', 'o', 'h', 'n']