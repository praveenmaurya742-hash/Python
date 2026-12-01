#MODULE 12 – SETS (MASTER TABLE)
#🔹 1️⃣ SET CREATION 
s = {1,2,3}
print(s)

#🔹 EMPTY SET (IMPORTANT)
#💻 Correct
s =set()
print(s)
print(type(s))
#🔹 2️⃣ SET FEATURES
data ={10,"Python",True}
print(data)

#🔹 3️⃣ LIST vs SET
nums =[1,2,2,3]
unique =set(nums)
print(unique)

#🔹 4️⃣ UNIQUE VALUES
nums =[1,2,2,3,4,4]
unique_nums = set(nums)
print(unique_nums)

#🔥 5️⃣ SET METHODS – COMPLETE TABLE
#🔹 1. ADD / UPDATE METHODS
#add()
s ={1,2}
s.add(3)
print(s)
s.update([4,5])
#🔹 2. REMOVE METHODS
s = {1,2,3}
s.remove(2)
print(5)
s.discard(5)
print(s)
#pop()
s = {10,20,30}
item = s.pop()
print("Removed:",item)
print("Remaining:",s)
#clear()
s = {1,2,3}
s.clear()
print(s)

#🔹 3. SET OPERATIONS (VERY IMPORTANT 🔥)
a = {1, 2}
b = {1, 2, 3}
c = {4, 5}

print(a.issubset(b))
print(b.issuperset(a))
print(a.isdisjoint(c))
#🔹 REAL-LIFE STUDENT EXAMPLE
python_students = {"Rahul", "Amit", "Neha"}
java_students = {"Amit", "Riya", "Neha"}

print("Common Students:", python_students.intersection(java_students))

#🔹 IMPORTANT CONCEPTS
#1. Duplicate remove automatically
s = {1,1,2,2,3}
#2. Order fixed nahi hota
s= {3,1,2}
print(s)


#✅ 1. Remove duplicates
nums =[1,2,2,3,4,4]
print(set(nums))

#✅ 2. Common values
a = {1,2,3}
b = {2,3,4}
print(a&b)
#✅ 3. Unique students
students = ["Amit", "Rahul", "Amit", "Neha"]

unique_students = set(students)
print(unique_students)
