x = 50
y = x
print(x)
print (y)
print (id(x)) # Prints the identity id (memory location )of x
print (id(y))
print(type(x)) # Prints the data type of x

a,b,c = 1,2,"Python"
print(a)
print(b)
print(a,b,c)


s1 = "Python"
print(s1)
print(s1[0]) #Prints the 0th index value (P)
print(s1[2:4]) #Prints the index value from 2 to 4 (th) which is n-1
print(s1[-1]) #Prints the value from reverse order
print(s1[-6]) #Prints the value from Reverse (P)
print(s1.upper()) #Prints the entire string in upper case
print(s1.lower()) #Prints the entire string in lower case
#print(s1[-7]) #Throws string index out of range error
s2 = "Hello"
print(s1+s2) #concatenates s1 and s2 and Prints PythonHello
print(s1*2) #Prints the s1 value 2 times - PythonPython
print(s1+ " " + "Hello") #Prints Python Hello
