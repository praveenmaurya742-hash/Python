#🔹 Module 16 – Error Handling (Master Table)
#🔹 1️⃣ Common Errors
#🔹 2️⃣ try-except Concept
try:
    risky_code
except:
    class error_handling_code:
        ...

    error_handling_code

#🔹 Example 1 – Simple Error Handling
try:
    print(10/0)
except:
    print("Error")

#🔹 Example 2 – User Input Error
try:
    age = int(input("Enter age:"))
    print("Your age is", age)
except:
    print("Please enter a vaild number")


#🔹 Example 3 – TypeError Handle karna
try:
    print("Age"+20)
except:
    print("String aur number ko direct add nahi kar sakte")

#🔹 Example 4 – NameError Handle karna
try:
    print(x)
except:
    print("Variable define nahi hai")

#🔹 try-except with Specific Error
try:
    num =int("Ten")
except ValueError:
    print("Please enter only numbers")

#🔹 Multiple Except Example
try:
    num =int(input("Enter number:"))
    print(10/num)
except ValueError:
    print("Invalid number input")
except ZeroDivisionError:
    print("0 se divide nahi kar sakte")

#🔹 Multiple Except Example
try:
    num =int(input("Enter number:"))
except:
    print("Invalid input")
else:
    print("You entered:", num)

#🔹 finally with Error Handling
try:
    print(10/2)
except:
    print("Error")
finally:
    print("Program ended")

#🔹 else vs finally
#try:
#    risky_code
#except:
 #   error_handling_code
#else:
#   no_error_code
#finally:
 #   always_run_code

#✅ 1. Division Safe Program
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(a / b)
except:
    print("Something went wrong")

#✅ 1. Division Safe Program
try:
    num = int(input("Enter a number:"))
    print("You entered:",num)
except:
    print("Please enter only numbers")

#✅ 3. NameError Example
try:
    print(name)
except:
    print("Variable not found")

#✅ 4. Specific Error Handling
try:
    print(int("hello"))
except:
    print("Text ko integer me convert nahi kar sakte")

