#🔹 Module 13 – Dictionary (Master Table)
#🔹 1️⃣ Dictionary Creation
student = {"Amit":"Amit","Age":20}

# dictionary features
data = {"name":"Amit","course":"Puthon","active":True}
print(data)

#🔹 2️⃣ Value Access using Key
student = {"name": "Amit", "age": 20}

print(student["name"])
print(student["age"])

#safe Access usingb get()
student = {"name": "Amit", "age": 20}

print(student.get("city"))

#🔥 3️⃣ Dictionary Methods – Complete Table
#🔹 Access Methods
#keys()
student ={"name": "Amit"}

# values{}
student ={"name":"Amit","age":20}
print(student.values())
#items()
student ={"name":"Amit","age":20}
print(student.items())

#🔹 4️⃣ Loop with Dictionary
student ={"name":"Amit","age":20}
for key, value in student.items():
  print(key,"=",value)

#🔹 5️⃣ Add / Update Dictionary Data
#🔹 Add new key
student ={"name":"Amit","age":20}
student["city"] ="Bhopal"
print(student)

#🔹 Update existing value
student ={"name":"Amit","age":20}
student["Age"] =21
print(student)
#🔥 Dictionary Methods – Add / Update / Remove / Copy
#🔹 Add / Update Methods
#update()
student ={"name":"Rahul","age":20}
student.update({"age":21,"city":"Bhopal"})
print(student)

#🔹 setdefault() Method
student ={"name":"Rahul","age":20}
print(student.setdefault("city","Bhopal"))
print(student)

#🔹 Remove Methods
#🔹 pop() Method
student ={"name":"Rahul","age":20,"course":"Python"}
removed =student.pop("course")
print(removed)
print(student)

#🔹 popitem() Method
student = {"name": "Rahul", "age": 20, "course": "Python"}

print(student.popitem())
print(student)

#🔹 clear() Method
student ={"name":"Rahul","age":20}
student.clear()
print(student)

#🔹 del Keyword
student ={"name":"Rahul","age":20,"city":"Bhopal"}
del student["age"]
print(student)

#🔹 copy() Method
student ={"name":"PRaveen","age":20}
new_student = student.copy()
print(new_student)

#🔹 fromkeys() Method
keys =["name","age","city"]
new_dict = dict.fromkeys(keys,"Not Given")
print(new_dict)

#🔥 Complete Combined Example
student ={
  "name":"Rahul",
  "age": 20,
  "course":"Python"
  }

print(student.get("name"))

student["city"] ="Bhopal"
student.update({"age":21})
student.pop("course")

for key, value in student.items():
  print(key,"=",value)
