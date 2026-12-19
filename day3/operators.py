import math

#
# #Declare your age as integer variable
# age = 37
# #Declare your height as a float variable
# height = 5.9
# #Declare a variable that store a complex number
# complex_nmber = 3+4j
# #Write a script that prompts the user to enter base and height of the triangle and calculate an area of this triangle (area = 0.5 x b x h).
# #input() shows your prompt and waits for the user to type. Whatever they type comes back as one single string — always a string, even if they type numbers.
# #Step 2: .split() chops that string into a list Now .split() runs on that string. With no argument, it splits on whitespace: '4 5'.split()   # ['4', '5']   ← a list of two strings
# base, height = input("enter the base and height of the triangle separated by a space: ").split()
# base = float(base)
# height = float(height)
# area = 0.5 * base * height
# print("Area of the Traangle is:", area)
#
# ## Other way onle liner
# #base , height = map(float,input("Enter the base and height of the triangle separated by a space: ").split())
#
# #Write a script that prompts the user to enter side a, side b, and side c of the triangle. Calculate the perimeter of the triangle (perimeter = a + b + c).
# sidea , sideb, sidec =input("Enter the three sides of the traingle separated by sace  : ").split()
# perimiter = int(sidea) + int(sideb) + int(sidec)
# print("Perimeter of the triangle is:", perimiter)
#
# #Get length and width of a rectangle using prompt. Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))
# length , width = map(float, (input("Enter the length and width of the Rectangle separated by comma: ").split(",")))
# area_of_rectangle = length * width
# print("Area of the Rectangle=:", area_of_rectangle)
# perimeter_of_rectangle = 2 * (length + width)
# print("Perimeter of the Rectangle = ", perimeter_of_rectangle)
#
# # Get radius of a circle using prompt. Calculate the area (area = pi x r x r) and circumference (c = 2 x pi x r) where pi = 3.14.
# radius, = map(float, (input("Enter the radius of the circle:").split(',')))
# pi = 3.14
# area = pi * radius * radius
# circumferenec = 2 * pi * radius
# print("Circle: Area is:", area, "Circumference:", circumferenec)
#
# #Calculate the slope, x-intercept and y-intercept of y = 2x -2
# slope_m = 2
# print("Slope_first is:", slope_m)
# y_intercept= 2 * 0 -2
# print("y_intercept is: ",y_intercept)
# x_intercept= (0 + 2)/2
# print("x_intercept:", x_intercept)
#
# #Slope is (m = y2-y1/x2-x1). Find the slope and Euclidean distance between point (2, 2) and point (6,10)
#
# x1,x2,y1,y2=2,6,2,10
# slope_second = (y2-y1)/(x2-x1)
# print("slop is:", slope_second)
# eucledean_dist = math.sqrt((x2-x1)**2 + (y2-y1)**2)
# print("eucledean distance:", eucledean_dist)
#
# #Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.
# repeat = True
# while repeat:
#     x = int(input("Enter the value of x for y = x^2 + 6x + 9:"))
#     y=x**2 + 6*x +9
#     print("x=",x, "y=",y)
#     more_entries=input("Do you want to enter more values?:")
#     if more_entries == "YES":
#         repeat = True
#     else:
#         repeat = False
#
# #Find the length of 'python' and 'dragon' and make a falsy comparison statement.
# string_1 = "python"
# string_2 = "dragon"
# print(len(string_1) != len(string_2))
#
# #Use and operator to check if 'on' is found in both 'python' and 'dragon'
# string_1 = "python"
# string_2 = "dragon"
# print(("on" in string_1) and ("on" in string_2))
#
# #I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence.
# text = "I hope this course is not full of jargon"
# if "jargon" in text:
#     print("yes, the word jargon is present in :", text)
#
# #Find the length of the text python and convert the value to float and convert it to string
# text_1 = "python"
# float_value = float(len(text_1))
# print("Float value of python is:",float_value )
# string_value = str(float_value)
# print("string value of python is:", string_value)
#
# #Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
# # %modulo gives remiander, //(floor division) gives quotient
# number=int(input("enter the number to verify eve or odd:"))
# if number % 2==0:
#     print("The number is even")
# else:
#     print("The number is odd")
#
# #Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
# div = 7//3
# int_converted = int(2.7)
#
# if div == int_converted:
#     print("div and int_converted are same")
# else:
#     print("div and int_converted are different")
#
# #Check if type of '10' is equal to type of 10
# # To check if the two types are equal, use the comparison operator ==:
# print(type("10") == type(10)) #false
#
# #Check if int('9.8') is equal to 10
# number_2 = int(9.8)
# number_3 = 10
# if (number_2 == number_3):
#     print("Both are equal")
# else:
#     print("Both are not equal")
#
#
# #Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
# hours, rate = map(float,(input("enter the hours and rate/hour separated by comma:")).split(','))
# pay = rate * hours
# print("pay is:", pay)
#
# #Write a script that prompts the user to enter number of years. Calculate the number of seconds a person can live. Assume a person can live hundred years
# year_lived=int(input("Enter number of years you have lived:"))
# seconds_in_year = 365 * 24 * 60 * 60
# max_age = 100
# max_age_in_sec = max_age * seconds_in_year
# age_person_can_live=max_age_in_sec - (year_lived * seconds_in_year)
# print("Number of seconds a person can live:", age_person_can_live)


#print("hello") ## by default moves the cursor to next line
#print("hello",end=" ") #prints hello and then space instead of new line
# n     n⁰    n¹    n²    n³
# ─────────────────────────────
# 1     1     1     1     1        ← n=1
# 2     1     2     4     8        ← n=2
# 3     1     3     9     27       ← n=3
# 4     1     4     16    64       ← n=4
# 5     1     5     25    125      ← n=5

for n in range(1,6):
    print(n, end=" ")
    for j in range(4):
        print(n ** j, end=" ")
        #print()
    print()
