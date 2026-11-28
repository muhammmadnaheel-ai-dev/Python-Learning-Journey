

#   Question 1 Create a calculator using `if/elif/else` that supports `+`, `-`, `*` and `/`.


num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if operator == "+":
    print("Result:", num1 + num2)

elif operator == "-":
    print("Result:", num1 - num2)

elif operator == "*":
    print("Result:", num1 * num2)

elif operator == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Cannot divide by zero!")

else:
    print("Invalid operator!")



 # Question 2 Take a number and print its multiplication table using a loop.



Table_Num = int(input ("Enter Number of Table"))
   
for i in range(1,11):
    print(Table_Num , "X" , i , "=", i*Table_Num )


# Question 3 Calculate the factorial of a number using a loop.

     
Fact_Num = int(input("Enter Number For Factorial "))

factorial = 1

for i in range(1, num+i):
    factorial = factorial * 1 
print("Factorial of ", num ,"is", factorial)


# Question 4 Check whether a given number is prime or not.

Prime_num = int(input("Enter Number For Prime Number"))
if num <= 1:
    print("Not A Prime Number")
else:
    for i in range (2 ,Prime_num):
        if Prime_num % i == 0 :
            print("Not A Prime Number")
            break
    else:
        print("Prime Number")


# Question 5

Reverse_Num = int(input("Enter Number T o take Reverse"))
reverse = 0
while Reverse_Num > 0:
    digit - Reverse_Num % 10
    reverse = reverse*10+ digit
    num = num // 10
print("Reverse Number :", reverse)


