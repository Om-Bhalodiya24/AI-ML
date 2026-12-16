# #Concate
# a = "Hello"
# b = "World"
# print(a + " " + b)
# print(a[4])

# for ch in a:
#     print(ch)

# #a[2]=o "Give a Error in Python strings are immutable"

# #Slicing
# w="Python"
# print(w[2:4])
# print(w[2:len(w)])
# print(w[0:])
# print(w[:])
# print(w[-1:-7:-2])

# #String Formatting 
# #1. Format()
# name = "Alice"
# age = 30
# #Normal formatting
# print("My name is {} and I am {} years old.".format(name, age))
# #Positional formatting or Index formatting
# print("My name is {1} and I am {0} years old.".format(age, name))
# #value formatting
# print("My name is {n} and I am {a} years old.".format(n=name, a=age))

# #2.F-strings
# a=10
# b=20
# print(f"Sum of {a} and {b} is {a+b}")

# #List
# a=[1,2,3,4,5,"Hello",12.5]
# print(a,len(a))
# a[3]=10
# print(a)
# print(a[-3:-1])

# #List Functions
# l=[5,2,3,4,1]

# #1.append
# l.append(6)
# print(l)

# #2.insert
# l.insert(2,10)
# print(l)

# #3.remove
# l.remove(10)
# print(l)

# #4.sort
# l.sort()#for ascending order
# print(l)
# l.sort(reverse=True)#for descending order
# print(l)

# #5.reverse
# l.reverse()
# print(l)

# #Loops with List
# for i in l: 
#     print(i)

# #Print the index using loop for the matching value
# for i in range(len(l)):
#     if l[i]==4:
#         print("Index of 4 is:",i+1)
#         break

# #Tuple
# t=(1,2,3,4,5,"Hello",12.5)
# print(f"Tuple: {t} \nLength: {len(t)} \nType: {type(t)}")

# # t[3]=10 #Tuples are immutable so this will give an error    

# #Note : - For single element tuple we need to add a comma after the element otherwise it will be considered as a normal variable.
# ta=(1,)
# # ta=(1) #This is not a tuple , Type of ta is int.
# print(f"Single element tuple: {ta} \nLength: {len(ta)} \nType: {type(ta)}")

# #Loops with Tuple
# for i in t: 
#     print(i)

# #Sliceing with Tuple
# print(t[2:5])

# #Methods with Tuple
# #1.count
# print(t.count(1))

# #2.index
# print(t.index(1))

#Dictionary 
info={
    "name":"Om Bhalodiya",
    "cpi":8.11,
    "subject":["maths","science"],
    3.14 : "PI value"
}

print(info)
print(type(info))
print(info[3.14])
info[3.14]="PI value is 3.14"
print(info[3.14])

#Methods in dictionary
#1.keys
print(info.keys())

#2.values
print(info.values())

#3.items
print(info.items())

#4.get
print(info.get("name"))

#5.update
info.update({"name":"Ram Patel"})
print(info.get("name"))
