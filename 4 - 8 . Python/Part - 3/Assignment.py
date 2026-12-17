# #Question -  1
# '''Ask the user for a string and check whether it is a palindrome or not.Q1
# A "palindrome" is a string which is same when we read it forward & backward. Eg -
# “madam”, “racecar” etc.'''

# str=input("Enter a string: ")
# if str==str[::-1]:
#     print("The string is a palindrome.")
# else:
#     print("The string is not a palindrome.")

# #Question - 2
# '''Given a list of integers compute the average of all numbers in the list.'''
# l=[1,2,10,50,25,60,12]
# sum=0
# for i in l:
#     sum += i
# avg=sum/len(l)
# print(f"avrage of the list is : {avg}")

# #Question - 3
# '''Input two lists of integers from the user. Merge them into one list and sort the
# result.
# list1 = [1, 2, 7] 
# list2 = [2, 4, 5]
# result = [1, 2, 3, 54, 5, 7]'''

# list1=[]
# list2=[]
# for x in input("Enter the first list of integers separated by spaces: ").split():
#     list1.append(int(x))
# for x in input("Enter the second list of integers separated by spaces: ").split():
#     list2.append(int(x))
# result = sorted(list1 + list2)
# print("Merged and sorted list:", result)

# #Question - 4
# '''Given a tuple of integers, create:
#     * A tuple of all even numbers
#     * A tuple of all odd numbers'''

# tuple=(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
# even_tuple = ()
# for t in tuple:
#     if t % 2 == 0:
#         even_tuple += (t,)
        
# odd_tuple = ()
# for t in tuple:
#     if t % 2 != 0:
#         odd_tuple += (t,)
# print("Even numbers tuple:", even_tuple)
# print("Odd numbers tuple:", odd_tuple)

# #Question - 5
# '''Create a dictionary where:
# • Keys = student names
# • Values = marks (integer)
# Write a menu-based program where user presses a key (ʼAʼ, ‘Bʼ, ‘Cʼ, ‘Dʼ)
# depending on the operation they want to perform on the dictionary:
# 1. A - Add a student
# 2. B - Update marks
# 3. C - Search for a student
# 4. D - Display all students and marks'''

# student_dict = {}  
# while True:
#     case = input("Enter your choice (A for Add, B for Update, C for Search, D for Display, Q for Quit): ").upper() 
#     match case:
#         case 'A':
#             name = input("Enter student name: ")
#             marks = int(input("Enter marks: "))
#             student_dict[name] = marks
#             print(f"Added {name} with marks {marks}.")

#         case 'B':
#             name = input("Enter student name to update marks: ")
#             if name in student_dict:
#                 marks = int(input("Enter new marks: "))
#                 student_dict[name] = marks
#                 print(f"Updated {name}'s marks to {marks}.")
#             else:
#                 print(f"{name} not found in the dictionary.")

#         case 'C':
#             name = input("Enter student name to search: ")
#             if name in student_dict:
#                 print(f"{name} has marks {student_dict[name]}.")
#             else:
#                 print(f"{name} not found in the dictionary.")

#         case 'D':
#             print("\n--------------All students and marks--------------")
#             for name, marks in student_dict.items():
#                 print(f"Name of the student is {name} and marks are {marks}.")

#         case 'Q':
#             print("Exiting the program.")
#             break

# #Question - 6
# '''Given a list of words:
# words = ["apple", "banana", "cherry", "date", "elderberry"]
# create a dictionary that maps each word to its length.'''
# words = ["apple", "banana", "cherry", "date", "elderberry"]
# word_dict = {word: len(word) for word in words}
# print("Dictionary mapping words to their lengths:\n", word_dict.items())

# #Question - 7
# '''Write a program that takes a string from the user and prints the number of
# spaces in the string.'''
# user_string = input("Enter a string: ")
# space_count = user_string.count(" ")
# print(f"The number of spaces in the string is: {space_count}")

# #Question - 8
# '''Write a program to check whether two lists share no common elements.
#     # share no common elements list1 = [1, 2, 3, 4] list2 = [5, 6, 7, 8]
#     # share common elements list1 = [1, 2, 3] list2 = [3, 4]'''
# l1=[1, 2, 3, 4]
# l2=[5, 6, 7, 8]
# #l2=[3, 4]
# list1_set = set(l1)
# list2_set = set(l2)
# if list1_set.intersection(list2_set):
#     print("The two lists share common elements.")
# else:
#     print("The two lists share no common elements.")

# #Question - 9
# '''Given a list, print all elements that appear more than once in the list.'''
# l=[1, 2, 3, 4, 5, 1, 2, 6, 7]
# m=[]
# for i in set(l):
#     if l.count(i) > 1:
#         m.append(i)
# print("Elements that appear more than once in the list:", m)

#Question - 10
'''Ask the user for a string and print:
• All unique characters
• The count of unique characters'''

str=input("Enter a string: ")
unique_chars = set(str.lower())
print("Unique characters:", unique_chars)
print("Count of unique characters:", len(unique_chars))