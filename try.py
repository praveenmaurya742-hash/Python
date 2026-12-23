# list comprehension kya hota hai?
nusm =[x for x in range(5)]

print(nusm )

#with condition (important)
even =[x for x in range(10) if x%2 == 0]
print(even)

# with OPeration
squraes =[x*x for x in range (50)]
print(squraes)

# string example 
names = ["Amit","rahul", "neha"]
upper_names = [name.upper() for name in names]
print(upper_names)

# conditional experssion
nums =[1,2,4,5]
result = ["Even" if x%2 ==0 else "Odd" for x in nums]
print(result)

words = ["Python","Java","C"]

lengths = [len(w) for w in words]
print(lengths)

