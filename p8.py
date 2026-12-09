#🔹 Module 14 – Functions 
#🔹 Module 14 – Functions 
def greet():
    print("Hello Praveen")

#🔹 2️⃣ Function Call (Run karna)
def greet():
    print("Hello Praveen")
greet()

#🔹 3️⃣ Function with Parameter
def greet(name):
    print("Hello", name)
greet("Praveen")
greet("Maurya ji")

#🔹 4️⃣ Multiple Parameters
def add(a,b):
    return a+b
result = add( 10,5)
print(result)

#5️⃣ print() vs return (Very Important)
#Python Mein print() Aur return Ka Difference
#💻 Using print()
def add(a,b):
    print(a+b)
add(5,8)

#Python Functions Task
#1️⃣ Even Odd Checker function banao.
def even_odd(num):
    if num % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

even_odd(10)
even_odd(7)

#2️⃣ Pass/Fail checking function banao.
def check_result(marks):
    if marks >= 33:
        print("Pass")
    else:
        print("Fail")
check_result(74)
check_result(12)

#3️⃣ 2 numbers me largest number find karne ka function banao.
def largest(a,b):
    if a>b:
        print(a, "is largest")
    elif b> a:
        print(b, "is largest")
    else:
        print("Both are Equal")
largest(50,30)
largest(20, 80)

#4️⃣ Kisi number ka multiplication table print karne ka function banao.
def table(num):
    for i in range(1,11):
        print(num, "x",i, "=", num*i)
table(6)

#5️⃣ Rectangle area calculate karne ka function banao.
#Formula:
#Area=length×widthArea = length \times widthArea=length×width
def rectangle_area(length, width):
    area = length * width
    return area
result = rectangle_area(12,7)

print("Rectangle Area:", result)

#6️⃣ Simple calculator function banao.
def calculator(a, b, operator):

    if operator == "+":
        return a + b

    elif operator == "-":
        return a - b

    elif operator == "*":
        return a * b

    elif operator == "/":
        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero"

    else:
        return "Invalid Operator"


print(calculator(10, 5, "+"))
print(calculator(10, 5, "-"))
print(calculator(10, 5, "*"))
print(calculator(10, 5, "/"))

#7️⃣ Voting eligibility check karne ka function banao.
def voting(age):
    if age >= 18:
        print("Eligible for Voting")
    else:
        print("Not Eligible for Voting")
voting(30)
voting(14)

#8️⃣ String reverse karne ka function banao.
def reverse_string(text):
   return text[:: -1]

print(reverse_string("Python"))
print(reverse_string("Praveen"))

#9️⃣ String me vowels count karne ka function banao.
def count_vowels(text):
    vowels = "aeionAEIOU"
    count = 0

    for char in text:
        if char in vowels:
            count +=1
    return count
print(count_vowels("Python programming"))

#🔟 Student grade calculate karne ka function banao.
def calculate_grade(marks):

    if marks < 0 or marks > 100:
        return "Invalid Marks"

    elif marks >= 90:
        return "A+ Grade"

    elif marks >= 80:
        return "A Grade"

    elif marks >= 70:
        return "B Grade"

    elif marks >= 60:
        return "C Grade"

    elif marks >= 33:
        return "D Grade"

    else:
        return "Fail"


print(calculate_grade(95))
print(calculate_grade(75))
print(calculate_grade(25))
