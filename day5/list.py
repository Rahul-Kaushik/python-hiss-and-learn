#Two ways to create a list

#first
lst = list() #empty list
print(len(lst))
#second
lst = []

fruits =["Banana","Mango","Orange"]
vegetables = ['Tomato', 'Potato', 'Cabbage','Onion', 'Carrot']      # list of vegetables
animal_products = ['milk', 'meat', 'butter', 'yoghurt']             # list of animal products
web_techs = ['HTML', 'CSS', 'JS', 'React','Redux', 'Node', 'MongDB'] # list of web technologies
countries = ['Finland', 'Estonia', 'Denmark', 'Sweden', 'Norway']

print(len(fruits))
print(fruits)

#Lists can have items of different data types
lst = ["Rahul","35",{'country':'Finland', 'city':'Helsinki'},24.7]
print(lst)
print("************************Accessing List Items Using Positive Indexing***********************************")
#Accessing List Items Using Positive Indexing
# A list index starts from 0
print(lst[0])
print(lst[1])
print(lst[2])
#Accessing List Items Using Negative Indexing
print(lst[-1])
print(lst[-2])
print("************************Unpacking List Items***********************************")
#Unpacking List Items
# Putting * before a name makes it a "catch-all" — it grabs all the remaining items as a list:
first_item, second_item, third_item, *rest = lst
print(first_item) #Rahul
print(second_item) #35
print(third_item)
print(rest)

fruits = ['banana', 'orange', 'mango', 'lemon','lime','apple']
first_fruit , second_fruit, *rest =fruits
print(first_fruit)
print(second_fruit)
print(rest)

#Second example of unpacking
first, second, third,*rest, tenth = [1,2,3,4,5,6,7,8,9,10]
print(rest)

# Third Example about unpacking list
#The mechanism is: Python counts how many names come after the star, and reserves exactly that many items from the end for them. Everything else goes to the star.

#In your case there's exactly one name after *scandic — that's es. So Python reserves exactly 1 item (the last one) for es, and scandic gets everything up to that reserved item.
countries = ['Germany', 'France','Belgium','Sweden','Denmark','Finland','Norway','Iceland','Estonia']
gr, fr, bg, sw, *scandic, es = countries
print(gr)
print(fr)
print(bg)
print(sw)
print(scandic)
print(es)
print("************************Positive Indexing***********************************")
#Slicing Items from a List
# Positive Indexing: We can specify a range of positive indexes by specifying the start, end and step, the return value will be a new list. (default values for start = 0, end = len(lst) - 1 (last item), step = 1)
fruits = ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[0:4] #it returns all the fruits
print(all_fruits)
all_fruits = fruits[0:] # if we don't set where to stop it takes all the rest
orange_and_mango = fruits[1:3]
print("****************************Negative Indexing*******************************")
#Negative Indexing: We can specify a range of negative indexes by specifying the start, end and step, the return value will be a new list.
fruits = ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[-4:] # it returns all the fruits
print(all_fruits)
orange_and_mango = fruits[-3:-1] # it does not include the last index,['orange', 'mango']
orange_mango_lemon = fruits[-3:] # this will give starting from -3 to the end,['orange', 'mango', 'lemon']
reverse_fruits = fruits[::-1] # a negative step will take the list in reverse order,['lemon', 'mango', 'orange', 'banana']

print("********Modifying Lists:list is a mutable***********")
#Modifying Lists
# List is a mutable or modifiable ordered collection of items. Lets modify the fruit list.
fruits =['banana', 'orange', 'mango', 'lemon']
fruits[0] = "Avocado"
print(fruits)
fruits[1]="Apple"
print(fruits)
last_index = len(fruits) - 1
fruits[last_index] = 'lime'
print(fruits)

print("********Checking an item if it is a member of a list using in operator ***********")
#Checking an item if it is a member of a list using in operator. See the example below.
fruits = ['banana', 'orange', 'mango', 'lemon']
does_exist = "banana" in fruits
print(does_exist)
does_exist = "lime" in fruits
print(does_exist)

print("**** insert() method to insert a single item at a specified index in a list(other items are shifted to the right) ****")
#Inserting Items into a List
#We can use insert() method to insert a single item at a specified index in a list. Note that other items are shifted to the right. The insert() methods takes two arguments:index and an item to insert.

lst = ['item1','item2']
print(lst)
lst.insert(1,"item3")
print(lst)
print("****************** remove(): Removing Items Using remove() *******************")
#Removing Items from a List
lst =["item1","item2","item3"]
lst.remove("item3")
print(lst)
print("*************The pop() method removes the specified index, (or the last item if index is not specified)**************")
#Removing Items Using Pop
#The pop() method removes the specified index, (or the last item if index is not specified):
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.pop()
print(fruits)
fruits.pop(0)
print(fruits)
print("****************** del keyword: Removing Items Using Del *******************")
#Removing Items Using Del
#The del keyword removes the specified index and it can also be used to delete items within index range. It can also delete the list completely
lst = ['item1', 'item2']
del lst[0] # only a single item
print(lst)

fruits = ['banana', 'orange', 'mango', 'lemon', 'kiwi', 'lime']
del fruits[0]
print(fruits)       # ['orange', 'mango', 'lemon', 'kiwi', 'lime']
del fruits[1]
print(fruits)       # ['orange', 'lemon', 'kiwi', 'lime']
del fruits[1:3]     # this deletes items between given indexes, so it does not delete the item with index 3!
print(fruits)       # ['orange', 'lime']
del fruits
#print(fruits)       # This should give: NameError: name 'fruits' is not defined
print("****************** clear() method empties the list *******************")
#The clear() method empties the list:
# # syntax
#lst = ['item1', 'item2']
#lst.clear()

#Copying a List
#It is possible to copy a list by reassigning it to a new variable in the following way: list2 = list1. Now, list2 is a reference of list1, any changes we make in list2 will also modify the original, list1. But there are lots of case in which we do not like to modify the original instead we like to have a different copy. One of way of avoiding the problem above is using copy().
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits_copy = fruits.copy
print(fruits)

print("****************** join list using (+) operator *******************")
#Joining Lists
#There are several ways to join, or concatenate, two or more lists in Python.
#Plus Operator (+)
# syntax
#list3 = list1 + list2
positive_numbers = [1, 2, 3, 4, 5]
zero =[0]
negative_numbers =[-1,-2,-4,-3,-5]
integers = zero + positive_numbers + negative_numbers
print(integers) #[0, 1, 2, 3, 4, 5, -1, -2, -4, -3, -5]

fruits = ['banana', 'orange', 'mango', 'lemon']
vegetables = ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
fruits_vegetables = fruits + vegetables
print(fruits_vegetables)
print("****************** extend(): method allows to append list in a list *******************")
#Joining using extend() method The extend() method allows to append list in a list. See the example below.
## syntax
#list1 = ['item1', 'item2']
#list2 = ['item3', 'item4', 'item5']
#list1.extend(list2) # ['item1', 'item2', 'item3', 'item4', 'item5']
# extend always adds to the end — the list keeps its original items at the front.

num1 = [0, 1, 2, 3]
num2= [4, 5, 6]
num1.extend(num2) #append num2's items to the end of num1:
print("Numbers_1:",num1) #num1  →  [0, 1, 2, 3] + [4, 5, 6]  =  [0, 1, 2, 3, 4, 5, 6]
print("Numbers_2:",num2)
num2.extend(num1)
print("Numbers_1:",num1) #Numbers_1: [0, 1, 2, 3, 4, 5, 6]
print("Numbers_2:",num2) #num2  →  [4, 5, 6] + [0, 1, 2, 3, 4, 5, 6]  =  [4, 5, 6, 0, 1, 2, 3, 4, 5, 6]

print("****************** count() : method returns the number of times an item appears in a list *******************")
#Counting Items in a List
#The count() method returns the number of times an item appears in a list:
# # syntax
#lst = ['item1', 'item2']
#lst.count(item)

fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits.count("orange"))

print("****************** index() : method returns the index of an item in the list *******************")
#Finding Index of an Item
#The index() method returns the index of an item in the list:
# syntax
#lst = ['item1', 'item2']
#lst.index(item)

fruits = ["banana","Orange","Mango","Lemon"]
print("index of Mango is:",fruits.index("Mango")) #Case sould match

print("****************** reverse() : Reverses the order of a list *******************")
#Reversing a List
#The reverse() method reverses the order of a list.

# syntax
#lst = ['item1', 'item2']
#lst.reverse()

fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits.reverse())
print(fruits)
ages=[22, 19, 24, 25, 26, 24, 25, 24]
ages.reverse()
print(ages)

#Sorting List Items
#To sort lists we can use sort() method or sorted() built-in functions. The sort() method reorders the list items in ascending order and modifies the original list. If an argument of sort() method reverse is equal to true, it will arrange the list in descending order.

#sort(): this method modifies the original list
# syntax
#lst = ['item1', 'item2']
#lst.sort()                # ascending
#lst.sort(reverse=True)    # descending

fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.sort()
print(fruits) # sorted in alphabetical order, ['banana', 'lemon', 'mango', 'orange']
fruits.sort(reverse= True) #descendiing
print(fruits)
print("******************SORT() Original List is changed *******************")
ages = [22, 19, 24, 25, 26, 24, 25, 24]
print("Original List:",ages)
ages.sort()
print("New List :Ascending order(default):",ages)
ages.sort(reverse=True)
print("New List :Descending Order:",ages)

print("******************SORTED() Original List Remains Unchanged *******************")
#sorted(): returns the ordered list without modifying the original list Example:
fruits = ['banana', 'orange', 'mango', 'lemon']
print("Original List Given:",fruits)
new_list= sorted(fruits) #Apply sorted
print("Original List Unchanged after sort() operation:",fruits) #['banana', 'orange', 'mango', 'lemon']
print("New Sorted List in another variable:",new_list)   # ['banana', 'lemon', 'mango', 'orange']

fruits = ['banana', 'orange', 'mango', 'lemon']
fruits = sorted(fruits,reverse=True)
print(fruits)     # ['orange', 'mango', 'lemon', 'banana']
