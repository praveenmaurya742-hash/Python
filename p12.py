# Module 18 – List Comprehension (Table Summary)
nums= [x for x in range(0,50,2)]
print(nums)

#🔹 2️⃣ Normal Loop vs List Comprehension
nums =[]
for x in range(5,100,4):
    nums.append(x)

#🔹 3️⃣ With Condition (Important 🔥)
even =[x for x in range(100) if x%2==0]
print(even)

#🔹 4️⃣ With Operation
squares = [x*x for x in range(5,40)]
print(squares)

#🔹 5️⃣ String Example
names = ["amit","rahul","neha"]
upper_names =[name.upper() for name in names]
print(upper_names)

#🔹 6️⃣ Conditional Expression
nums = [1,2,3,4]
result = ["Even" if x%2 == 0 else "Odd" for x in nums]
print(result)

#🔹 🧪 Practice (Students ke liye 🔥)
# 1. Squares
nums = [x*x for x in range (10, 100)]
print(nums)

#2. Odd numbers 
odd =[x for x in range (10) if x%2!= 0]
print(odd)

# String Length
words =["Python", "Java","C"]
lengths = [len(w) for w in words]
print(lengths)

# 4. Uppercase
names =["ram","shyam"]
result = [ n.upper() for n in names]
print(result)

########
nums = [ 2,3,4,5 , 8,11,14,17]
result = [x*3 for x in nums if x > 8]
print(result)
