
greet = "Hello People, welcome to this world"
print(len(greet))

multi_line = '''Hello there !! My name is Rahul and I
like learning new tools and languages'''
print(multi_line)

first_name = "Rahul"
second_name = "kaushik"
full_name = first_name + second_name
print(len(first_name) > len(second_name))

print('I hope everyone is enjoying the Python Challenge.\nAre you ?') # line break
print("Days\tTopics\tExcercises")# adding tab space or 4 spaces
print("Day1\t5\t5")
print("Day2\t6\t20")
print('Day3\t5\t23')
print('Day4\t1\t35')
print('This is a backslash  symbol (\\)') # To write a backslash

#********* OLD STRING FORMATTING ****************

first_name = "Rahul"
last_name = "Kaushik"
language = "Telugu"
formatted_string = "I am %s %s. I teach %s" %(first_name, last_name, language)
print(formatted_string)

#********* NEW STRING FORMATTING ****************

first_name = "Rahul"
last_name = "Kaushik"
formatted_string = 'I am {} {}. I teach {}'.format(first_name,last_name, language)
print(formatted_string)

#default arguments
print("Hello {}, your balance is {}.".format("Adam", 230.2346))
# positional arguments
print("Hello {0}, your balance is {1}.".format("Adam", 230.2346))
# keyword arguments
print("Hello {name}, your balance is {blc}.".format(name="Adam", blc=230.2346))
# mixed arguments
print("Hello {0}, your balance is {blc}.".format("Adam", blc=230.2346))
# integer arguments
print("The number is:{:d}".format(123))
# float arguments
print("The float number is:{:f}".format(123.4567898))
# octal, binary and hexadecimal format
print("bin: {0:b}, oct: {0:o}, hex: {0:x}".format(12))


a=4
b=5
print('{}+{}={}'.format(a,b,a+b))
print('{}-{}={}'.format(a,b,a-b))
print('{}/{}={:.2f}'.format(a,b,a/b)) # limits it to two digits after decimal

#************** F string in Python****************

a=4
b=6
print(f'{a} + {b} = {a + b}')
print(f'{a} - {b} = {a-b}')

#************** Slicing in Python******************

#Accessing Characters in Strings by Index:  Slicing Python Strings
language = "Python"
print(language[0])
print(language[1])
print('last character is ' , language[len(language)-1])
print('last_letter:', language[-1])
print("first three:",language[0:3])
print("Last three:",language[3:6])
print("Last three:",language[-3]) # this will clice on previous string and will givet the value as h

# Reversing a string
# greeting[start : stop : step]
# start — where to begin (default: the beginning)
# stop — where to end, exclusive (default: the end)
# step — how many characters to move each time, and in which direction (default: 1)
# When you leave a slot blank, Python uses its default. In [::-1], both start and stop are blank, and step is -1:
# step = -1  → move backwards, one char at a time
# The direction of start and stop depended on the last step value if its negative then the direction starts from last character
greeting = "Hello World"
print(greeting[::-1])

#********************STRING METHODS*******************************

#capitalize(): Converts the first character of the string to capital letter
challenge = "thirty days of python"
print(challenge.capitalize())

#count(): returns occurrences of substring in string, count(substring, start=.., end=..). The start is a starting indexing for counting and end is the last index to count.
challenge = "Thirty Days of Python"
print(challenge.count("y"))
print(challenge.count("y",7,14))
print(challenge.count("th"))

#expandtabs(): Replaces tab character with spaces, default tab size is 8. It takes tab size argument
text= "thirty\tdays\tof\tPython"
print(text.expandtabs())
print(text.expandtabs(10))

#find(): Returns the index of the first occurrence of a substring, if not found returns -1
text= "thirty days of python"
print(text.find("y"))#5
print(text.find("5")) #-1

#rfind(): Returns the index of the last occurrence of a substring, if not found returns -1
print(text.rfind("y"))
print(text.find("5")) #-1

#index(): Returns the lowest index of a substring, additional arguments indicate starting and ending index (default 0 and string length - 1). If the substring is not found it raises a valueError.
substring = 'da'
print(text.index(substring))

#rfind is the mirror of find — the r stands for "right," so it searches from the right end and returns the position of the last occurrence:
"Coding For All".find("l")     # 12  — FIRST l (searching left to right)
"Coding For All".rfind("l")    # 13  — LAST l (searching right to left)
#rindex
print(text.rindex(substring))

#isalnum(): Checks  alphanumeric character: isalnum() returns True when every character is either a letter or a digit
# all letters → True
#all digits → True
#mix of letters and digits → True
#anything else mixed in (space, -, !, @, .) → False
print(text.isalnum())
text_1 = "30daysofPython"
text_2 = "ThirtyDaysPython"
print(text_1.isalnum()) # True — digits and letters, all alphanumeric
print(text_2.isalnum())  # True — all letters; letters ARE alphanumeric
print("Thirty Days".isalnum()) # False — the SPACE isn't a letter or digit
print("30-days".isalnum()) # False — the hyphen isn't alphanumeric
print("".isalnum()) #False empty string (needs at least one char)

#isalpha(): Checks if all string elements are alphabet characters (a-z and A-Z)
text = "Thirty Days of Python"
print(text.isalpha()) # False, space is once again excluded
text ="ThirtyDaysofPython"
print(text.isalpha()) # True
num = '123'
print(num.isalpha()) #false

#isdecimal(): Checks if all characters in a string are decimal (0-9)
text = "thirty days of python"
print(text.isdecimal()) #false
text = "123"
print(text.isdecimal())  #'123' is a string, but every character in it ('1', '2', '3') is a decimal digit — so isdecimal() returns True.
print("12.5".isdecimal()) #false  — the '.' isn't a digit
print("12a".isdecimal()) #False- a is not a digit
print("\u00B2".isdecimal()) #False - isdecimal() only accepts the plain digits 0–9. A superscript ² is a digit-like symbol, but it's not a plain decimal digit, so isdecimal() rejects it.

#isdigit(): Checks if all characters in a string are numbers (0-9 and some other unicode characters for numbers)
text = "thirty"
print(text.isdigit()) # False
text ='30'
print(text.isdigit()) # true
print('\u00B2'.isdigit()) # true

#isnumeric():Checks if all characters in a string are numbers or number related (just like isdigit(), just accepts more symbols, like ½)
#isidentifier(): Checks for a valid identifier - it checks if a string is a valid variable name
# islower(): Checks if all alphabet characters in the string are lowercase
# isupper(): Checks if all alphabet characters in the string are uppercase
# join(): Returns a concatenated string
#strip(): Removes all given characters starting from the beginning and end of the string
text = "thirty days of pythoonnn"
print(text.strip('noth')) # 'irty days of py'
#replace(): Replaces substring with a given string
challenge = 'thirty days of python'
print(challenge.replace('python', 'coding')) # 'thirty days of coding'
#split(): Splits the string, using given string or space as a separator
challenge = 'thirty days of python'
print(challenge.split()) # ['thirty', 'days', 'of', 'python']
challenge = 'thirty, days, of, python'
print(challenge.split(', ')) # ['thirty', 'days', 'of', 'python']
#swapcase(): Converts all uppercase characters to lowercase and all lowercase characters to uppercase characters
# challenge = 'thirty days of python'
print(challenge.swapcase())   # THIRTY DAYS OF PYTHON
challenge = 'Thirty Days Of Python'
print(challenge.swapcase())  # tHIRTY dAYS oF pYTHON

# ididentifier()
"name".isidentifier()       # True  — plain letters
"_name".isidentifier()      # True  — starting underscore is allowed
"name_1".isidentifier()     # True  — letters, digit, underscore
"age2".isidentifier()       # True  — digit is fine (just not first)

"2age".isidentifier()       # False — starts with a digit
"my name".isidentifier()    # False — contains a space
"my-name".isidentifier()    # False — hyphen isn't allowed
"first!".isidentifier()     # False — ! isn't allowed
"".isidentifier()           # False — empty string
