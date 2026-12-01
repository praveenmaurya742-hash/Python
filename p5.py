#MODULE 11 – TUPLES
#🔹 1️⃣ TUPLE CREATION
t1 = (1,2,3)
t2 = 1,2,3
print(t1)
print(t2)

#🔹 2️⃣ TUPLE FEATURES
data =(10,"Python",True)
print(data)

#🔹 3️⃣ TUPLE INDEXING
t = (10,20,30)
print([0])
print([-1])

#🔥 🔹 5️⃣ TUPLE METHODS (ONLY 2 METHODS)
#🔹 count() & index()
t =(20,30,40,50)
print(t.count(20))
print(t.index(30))

#🔹 6️⃣ TUPLE UNPACKING
data = (10,20)
a,b = data
print(a)
print(b)

#multiple example
student =("Rahul",21,"Bhopal")
name,age,city= student
print(name)
print(age)
print(city)
#🔹 7️⃣ TUPLE vs LIST (VERY IMPORTANT 🔥)
# list
items =["Milk","Bread"]
items.append("Butter")

#tuple
coordinates = (23.45,77.42)

#🔹 8️⃣ COMMON MISTAKES
student = ("Rahul",21,"Bhopal")
name,age,city = student
print(f"Name: {name}")
print(f"Age:{age}")
print(f"City:{city}")
