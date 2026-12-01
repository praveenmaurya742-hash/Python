#🔹 MODULE 10 – LISTS  
#🔹 1️⃣ LIST CREATION
num = [1,2,3]
students = ["Amit","Rahul","Neha"]

print(num)
print(students)

#🔹 2️⃣ LIST INDEXING
num = [1,2,3]
print(num[0])
print(num[2])
#🔥 🔹 3️⃣ LIST METHODS 
#🔹 1. ADD (INSERT) METHODS
# apperd()
a = [1,2];
a.append(3);
print(a)

#insert()
a = [1,2];
a.insert(1,5);
print(a)

#extend()
a = [1,2];
a.extend([3,4]);
print(a)

#🔹 2. REMOVE (DELETE) METHODS
# remove()

a = [1,2,3];
a.remove(2);
print(a)
#pop()
a =[1,2,3];
a.pop(1);
print(a)

#clear()
a = [1,2];
a.clear();
print(a)

#del()
a = [1,2,3];
del a[1];
print (a)

# 🔹 3. SEARCH METHODS
#index()
print([1,2,3].index(2))

#count()
print([1,2,2,3].count(2))

#🔹 4. SORTING & REVERSE
#sort()
a = [3,1,2];
a.sort();
print(a)

#sort(reverse = True)
a = [3,1,2];
a.sort(reverse=True);
print(a)

#reverse()
a = [1,2,3];
a.reverse();
print(a)

#🔹 5. COPY METHODS
a = [1,2];
b= a.copy();
print(b)

#list()
a =[1,2];

#🔥 🔹 COMPLETE COMBINED 
numbers = [10,20,30]
numbers.append(40)
numbers.insert(1,15)
numbers.remove(20)
numbers.sort()

print(numbers)

#🔹 REAL-LIFE EXAMPLE
students =[]
students.append("Rahul")
students.append("Amit")
students.append("Neha")

print(students)

#🔥 🔹 IMPORTANT CONCEPTS
#1. List Mutable hoti hai
a = [1,2,3]
a[0]= 10
print(a)

# 2. append() vs extend()
a = [1,2]
a.append([3,4])
print(a)

a = [1,2]
a.extend([3,4])
print(a)
