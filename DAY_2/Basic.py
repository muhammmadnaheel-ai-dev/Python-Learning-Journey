# Qyuestion 1 Create a function that takes two numbers and returns their sum.

def add_Number  (num1,num2):
    return num1 + num2


result = add_Number(12,34)
print("sum =" , result)


# Question 2 Create a function that checks whether a number is even or odd.


def check_num (num_O_E):
    if num_O_E % 2 == 0:
        return "Even"
    else:
      return  "Odd"


Num_Checking = int(input("Enter for checking Even or Odd"))

check = check_num (Num_Checking)
print("Number is ,", check)



# Question 3 Create a function that takes a list of numbers and returns their total sum.
def list_sum(numbers):
    total = 0 
    for num in numbers :
        total += num
    return total

my_list = list (map(int,(input("Enter the list for sum").split())))
result_list = list_sum(my_list)
print("Toltal Sum of list is :", result_list) 


# Question 4 Create a function that removes duplicate values from a list.
def remove_duplicates(numbers):
    unique_numbers = []

    for num in numbers:
        if num not in unique_numbers:
            unique_numbers.append(num)

    return unique_numbers


my_list1 = list(map(int, input("Enter numbers separated by spaces: ").split()))

result_dupl = remove_duplicates(my_list1)

print("Original List:", my_list)
print("List Without Duplicates:", result_dupl)


# Question 5 reate a dictionary containing student name, age, and marks. Display each value.

student = {
  "name": input("Enter ther Name"),
  "age":  int(input("Enter ther age")),
  "markes": float(input("Enter student marks: "))

}

print("\n Student Infromation :")
for key , value in student.items():
    print(key , ":" , value )