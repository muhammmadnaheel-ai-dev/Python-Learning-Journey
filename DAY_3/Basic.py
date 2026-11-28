# Question 1 Take a string from the user and print it in reverse order using slicing.
Slic_Num = int(input("Enter the Number"))
String_Reversa = Slic_Num[:: -1]

print("Orginal number", Slic_Num)

print("String Reversa", String_Reversa)


#Question 2 Write a program that counts the number of vowels (a, e, i, o, u) in a given string.

my_string = input("Enter the string")
vowel ="aeiou"
count = 0 
for char in vowel.lower:
    if char in vowel:
        count += 1

print("Total vowel is :" , count)



 # Questiobn 3  Palindrome Checker: Check whether a given word is a palindrome or not.

word = input("Enter a word: ")

if word.lower() == word[::-1].lower():
    print("Palindrome")
else:
    print("Not a Palindrome")



# Question 4 Create a text file named "student.txt", write your name, age, and university name into it, and then read and display its contents.

with open("student.txt", "w") as file:
    file.write("Nmae : Muhammad Naheel \n" )
    file.write("Age: 21 \n")
    file.write("University : CUI \n")

with open("student.txt", "r") as file:
    content = file.read()

print(content)


# Question 5 Create a Python dictionary containing student information and convert it into a JSON string.


import json

student = {
    "name": "Muhammad",
    "age": 20,
    "university": "CUI",
    "department": "Artificial Intelligence"
}

json_data = json.dumps(student, indent=4)

print(json_data)











