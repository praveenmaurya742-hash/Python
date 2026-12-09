#🔹 Module 15 – Built-in Functions 
#🔹 1️⃣ len() – Length nikaalne ke liye
#🔹 Table
name = "Python"
print(len(name))

#🔹 2️⃣ max() – Sabse badi value
marks = [45,78,90,66]
print(max(marks))

#🔹 3️⃣ min() – Sabse chhoti value
marks = [45, 78, 90, 66]
print(min(marks))

#🔹 4️⃣ sum() – Total jodna
expenses = [120,300,80]
print(sum(expenses))

#🔹 5️⃣ range() – Number sequence
print(list(range(6)))

print(list(range(30, 50)))

print(list(range(1, 20, 3)))

#🔹 range() with Loop (Most Common)
for i in range(1, 40, 5):
    print(i)

#🔹 Built-in Functions – Combined Example
nums = [10,20,5,60]
print("Length:",len(nums))
print("Maximun:",max(nums))
print("Minimum:",min(nums))
print("Total:",sum(nums))

#🔹 Mini Practice (Students ke liye)
#string length

word ="Programming"
print(len(word))

#max & min
nums = [10,40,50,3]
print(max(nums))
print(min(nums))

#Expemses total
expenses = [200,150,300]
print(sum(expenses))

#even numbers(1-20)
for i in range(2,31,3):
    print(i)
    