#Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
from hashlib import new


string = ['Thirty', 'Days', 'Of', 'Python']
print(" ".join(string))

#Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
string = ['Coding', 'For' , 'All']
print(" ".join(string))

#Declare a variable named company and assign it to an initial value "Coding For All".
company = "Coding For All"
print(company)

#Print the length of the company string using len() method and print().
print(len(company))
#Change all the characters to uppercase letters using upper() method.
print(company.upper())
#Change all the characters to lowercase letters using lower() method.
print(company.lower())

#Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All.
print(company.capitalize())
print(company.title())
print(company.swapcase())

#Cut(slice) out the first word of Coding For All string.
string = "Coding For All string"
print(string[0:6])

print(string.split()[0]) #split the entire line first and select the first word

#Check if Coding For All string contains a word Coding using the method index, find or other methods.
string = "Coding For All"
found_index = string.find("Coding")
print("found_index:",found_index)
if found_index != -1:
    print(f'Target word "coding" found at index:{found_index}')
else:
    print("word Coding not found")

# found_index = string.index("ABC")
#
# if found_index != -1:
#     print(f'Target word "Coding" found at index:{found_index}')
# else:
#     print("Target word 'Coding' not found")

#Replace the word coding in the string 'Coding For All' to Python.
string = "Coding For All"
print("original String is:",string)
replaced_value=string.replace("Coding", "Python")
print("New Replaced string is:",replaced_value)

#Change "Python for Everyone" to "Python for All" using the replace method or other methods.
string = "Python for Everyone"
replaced_string = string.replace("Everyone","All")
print("New Replaced string is:",replaced_string)

#Split the string 'Coding For All' using space as the separator (split()) .
string = "Coding For All"
split_string=string.split(" ")
print("Splitted string is:",split_string)

#"Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.
original_string = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
split_string=original_string.split(",")
print("Comma Separated value:",split_string)

#What is the character at index 0 in the string Coding For All.
string = "Coding For All"
print("Character at index 0 is :",string[0])

#What is the last index of the string Coding For All.
string = 'Coding For All'
last_index= len(string)-1
print("Last Index is:",last_index)

#What character is at index 10 in "Coding For All" string.
string = "Coding For All"
print(string[10]) #empty space so output will be a blank
print(f'[{string[10]}]') # this will print the blank on screen

#Create an acronym or an abbreviation for the name 'Python For Everyone'.
string = "Python For Everyone"
words = string.split()
P = words[0][0]
F = words[1][0]
E = words[2][0]
print("P is :",P)
print("F is:", F)
print("E is :",E)
Acronym = [P,F,E]
print(f'Acronym for "Python For Everyone" is: {"".join(Acronym)}')
#2. Make it work for any name, not just 3 words.
acronym = ""
for word in words:
    acronym += word[0]
print("Acronym:",acronym)

#Create an acronym or an abbreviation for the name 'Coding For All'.
string = "Coding For All"
acronym = ""
words = string.split()
for word in words:
    acronym += word[0]
print("Acronym is:", acronym)

#Use index to determine the position of the first occurrence of C in Coding For All.
string = "Coding For All"
find_character = string.index("C")
print(find_character)

#Use index to determine the position of the first occurrence of F in Coding For All
string = "Coding For All"
find_character = string.index("F")
print(find_character)

#Use rfind to determine the position of the last occurrence of l in Coding For All People.
string = "Coding For All"
find_character = string.rfind("l") #last l is 13 , count starts from left 0 index to last index 13
print(find_character)

#Use index or find to find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'Use index or find to find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
string = "You cannot end a sentence with because because because is a conjunction"
found_index = string.index("because")
print("found index is:", found_index)

#Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
string = "You cannot end a sentence with because because because is a conjunction"
target = "because because because"
start = string.index(target)
end = start + len(target)
output = string[start:end]
print(output)

#Does 'Coding For All' start with a substring Coding?
string = "Coding For All"
if string.startswith("Coding"):
    print("Yes")
else:
    print("No")

#Does 'Coding For All' end with a substring coding?
string = "Coding For All"
if string.endswith("coding"):
    print("Yes")
else:
    print("No")

#'   Coding For All      '  , remove the left and right trailing spaces in the given string.
string = '   Coding For All      '
new_string = string.strip(" ")
print(new_string)

#Which one of the following variables return True when we use the method isidentifier():
#30DaysOfPython
#thirty_days_of_python
print("30DaysOfPython".isidentifier()) #false
print("thirty_days_of_python".isidentifier())

#The following list coains the names of some of python libraries: ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.

string = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(" # ".join(string))

#Use the new line escape sequence to separate the following sentences.
# I am enjoying this challenge.
# I just wonder what is next.
print("I am enjoying this challenge.\nI just wonder what is next.")

#Use a tab escape sequence to write the following lines.
# Name      Age     Country   City
# Asabeneh  250     Finland   Helsinki
print("Name\tAge\tCountry\tCity\nRahul\t250\tFinland\tHelsinki")

#Use the string formatting method to display the following:
radius = 10
area = 3.14 * radius ** 2
#The area of a circle with radius 10 is 314 meters square.

print(f'radius = {radius}\narea=3.14 * radius ** 2')
print('The area of a circle with radius 10 is 314 meters square')
#Make the following using string formatting methods:

a = 8
b = 6

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b:.2f}")
print(f"{a} % {b} = {a % b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} ** {b} = {a ** b}")
