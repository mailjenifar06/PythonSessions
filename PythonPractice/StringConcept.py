s1 = "Hello Python"
s2 = "Hello String"

print (type(s1)) # Prints the datatype of s1 as <class 'str'> which is String
print (type(s2))
print(s1[9]) #Prints the 9th index value (h) of s1
print(s2[-4]) # prints the value from reverse order
print(s1[0:8]) #Prints the range value from index 0 to 5 (n-1)  Hello Py


print(s1+s2)
print(s1 + "\n" + s2) #Prints Hello Python and Hello String in new line
print(s1, "\n", s2) #Prints Hello Python and Hello String in new line
print(f"{s1} \n {s2}") # using f string to print in new line
print(s1*3) # Prints the s1 value 3 times

print("Hello" in s1) #prints true if hello is in s1
print("Java" in s2) #Prints false as Java is not available in s1
print("Java" not in s1) #prints true as Java is not available in s1

#Formatting operator
print("My name is %s and my age is %d" %("Tom", 23))
Name="Alice"
Age =23
print(f"My name is {Name} and I am {Age} years old")

print('Hi I\'m Jenifar') #\ is a String literal and will not be printed
print("I like \"Python\" language")