

#  Question 1 Take two numbers as input and display their sum, subtraction, multiplication and division.



num_1 = int(input("Enter The 1st Number"))
num_2 = int(input("Enter The 2nd Number"))


addition = num_1 + num_2
subtraction = num_1 - num_2
multiplication = num_1 * num_2


print("Addition =", addition)
print("Subtraction = ", subtraction)
print("multiplication =", multiplication)


if num_2 != 0:
    division = num_1 / num_2
else:
    print("Division", division)


#  Question 2  Take a number and check whether it is even or odd.

num = int(input("Enter a number: "))

if num  % 2 == 0:
    print("NUM is Even")
else:
    print('Num is Odd')



#  Question 3 Take a user's age and check whether they are eligible to vote.


Age = int(input("Enter Your Age"))

if age <= 18:
    print("Your eligible to vote. ")
else:
    print("Your Not eligible to vote.")




# Question 4 Take three numbers as input and find the largest one.




num_1 = int(input("Enter The 1st number"))
num_2 = int(input("Enter The 2nd number"))
num_3 = int(input("Enter The 3rd number"))

if num_1 > num_2 and num_1 > num_3:
    print('Num_1 is largest')
elif num_2 > num_1 and num_2 > num_3:
    print("Num_2 is largest")
else:
    print("Num_3 is largest")


    
#  Question 5  Convert Celsius into Fahrenheit using the appropriate formula.


celsius = float(input("Enter Temperature"))
fahrenheit = (celsius*9/5 )+32
print("Tenmpreature in Fahrenheit = " ,fahrenheit)



num1 = float(input("Enter the 1st number"))
operator = input("Enter the Operator - , + , * , /")
num2 = float(input("Enter 2nd Number"))
