def test():#Non parameterized function
    print("Hello")
test()

def abc(a):#Parameterized function
    print(a+10)
abc(10) #Calls abc() function with 10 as parameter

#optional parameter
def country(name = "India"):
    print(name)
country("USA") #Prints USA
country() #Prints India

#Pass a list to function
def getNames(list):
    for l in list:
        print(l)
names = ["USA", "UK", "India"]
getNames(names)

#Function with return
def sum(a,b):
    c=a+b
    return c
s= sum(10,20)
print(s)

def capitalName(country):
    if country =="India":
        return "NewDelhi"
    elif country == "USA":
        return "Washington DC"
    else:
        print("Country is not valid")
capitalName("India") # o/p New Delhi
capitalName("America") # o/p: Country is not valid

#Recursion - Function calling itself
#Factorial of given number: Factorial of 4 = 4*3*2*1

def fact(num):
    if num < 0:
        return "The number cannot be negative"
    elif num == 0 or num == 1:
        return 1
    else:
        return num * fact(num - 1)

print(fact(4))
print(fact(5))





