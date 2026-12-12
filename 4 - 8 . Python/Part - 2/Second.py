#If , elif , else
'''num=int(input("ENter the Number :: "))
if(num%2==0):
    print("The Number ",num," is Even Number")
else:
    print("The Number ",num," is Odd Number")'''

'''#Match Condition
color=input("Enter the Color :: ")

match color:
        case "red":
            print("This is red")
        case "Green":
            print("This is Green")
        case _:
            print("This is Defualt")'''

#Loops
'''#(1) While loops
num=int(input("Enter Which table you need :: "))
i=1
while (i<=10):
    print(num," X ",i," = ",num*i)
    i += 1'''

'''#(2) Foor Loops
#print 1 to 10 but not print 4 
for var in range(10):
    if(var==3):
        continue
    print(var+1)'''

#Functions 
'''#Basic Details Function
def emp(name,eid,salary):
    print(f"The Name of the Employee is :: {name}")
    print("The Id of the Employee is :: ",eid)
    print("The Salary of the ",salary)

Name=input("Enter Your Name :: ")
Eid=int(input("Enter the Employee Id :: "))
Salary=float(input("Enter the Salary :: "))
emp(Name,Eid,Salary)
# emp("Om Bhalodiya",101,10000)'''

'''#Defualt  value 
def sum(a=10,b=20):
    return a+b

print(sum(5))'''

'''#Lamda function
sum=lambda a,b: a+b
print(sum(10,20))'''

#Error in this Function tack it in consideration
'''#High order function 
def display(sum()): 
     print("Hello")  
display(sum())'''

#Factorial Finding with function
'''def fact(n):
    f=1
    ne=n
    for var in range(ne):
        f*=var+1
    return f

num=int(input("Enter the Number whoes factorial you need :: "))
print(fact(num))'''
