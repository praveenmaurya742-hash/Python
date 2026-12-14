#📁 Module 17 – File Handling
#🔹 1️⃣ File Open Karna ⭐
file = open("text1.txt","w")
file.write("Praveen")
file.close()

#🔹 2️⃣ File me Data Likha (write) ⭐
file = open("test.txt","w")
file.write("Hello")

file.close()

#🔹 3️⃣ File Close Karna ⭐
file.close()

#🔥 Complete Write Example
file =open("test.txt","w")
file.write("Hello Praveen")
file.close()
#🔹 4️⃣ File Read Karna ⭐
file =open("test.txt","r")
content =file.read()
print(content)
file.close()

#🔹 5️⃣ File Modes (IMPORTANT ⭐)
file =open("test.txt","a")
file.write("\nWelcome Praveen")
file.close()

#🔹 6️⃣ Best Practice 
with open("test.txt","w") as file:
    file.write("Hello Praveen")
#🔹 7️⃣ Error Handling ⭐
try:
    file = open("abc.txt","r")
    print(file.read())
except:
    print("File not found")

#🔹 🧪 Practice 
#✅ 1. Student Data Save

with open("student.txt","w") as file:
    file.write("Name:Praveen\nAge:22")

#✅ 2. File Read 
with open("student.txt","r") as file:
    print(file.read())

#✅ 3. Append Data
with open("student.txt","a") as file:
    file.write("\ncourse: Python")

#✅ 4. Error Handling
try:
    with open("data.txt","r") as file:
        print(file.read())
except:
    print("File not found")