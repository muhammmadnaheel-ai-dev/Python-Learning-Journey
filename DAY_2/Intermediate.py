#   Question 1 Create a function that takes a list of numbers and returns them in ascending order.
def sort_list (numbers):
    numbers.sort()
    return numbers


my_list1 = list(map(int,input ("enter number :").split()))
result_1 = sort_list(my_list1)
print("Assendinfg order :", result_1)


# Question 2 Create a function that takes a sentence and counts how many times each word appears using a dictionary.
def word_counter(sentence):
    words = sentence.split()
    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    return word_count


my_sentence = input("Enter a sentence: ")

result = word_counter(my_sentence)

print("Word Count:", result)

# Question 3 Find the common elements between two lists using sets.
def common_elements(list1, list2):
    set1 = set(list1)
    set2 = set(list2)

    return set1.intersection(set2)


list1 = list(map(int, input("Enter first list: ").split()))
list2 = list(map(int, input("Enter second list: ").split()))

result = common_elements(list1, list2)

print("Common Elements:", result)

# Question 4 Create a new list containing only even numbers from an existing list using list comprehension.

def even_numbers(numbers):
    even_list = [num for num in numbers if num % 2 == 0]

    return even_list


my_list = list(map(int, input("Enter numbers: ").split()))

result = even_numbers(my_list)

print("Even Numbers:", result)

# Question 5 Create a dictionary containing student names and marks. Find the highest marks and calculate the average.

def marks_system(students):
    highest = max(students.values())
    average = sum(students.values()) / len(students)

    return highest, average


students = {
    "Ali": 85,
    "Ahmed": 90,
    "Sara": 95,
    "Naheel": 80
}

highest, average = marks_system(students)

print("Student Marks:", students)
print("Highest Marks:", highest)
print("Average Marks:", average)


