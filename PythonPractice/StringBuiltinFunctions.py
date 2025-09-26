str = "this is my python code and I like this code"
print(str)
print(str.capitalize()) #first letter of string will be capitalize

print(str.count("code")) #Prints 2 as code is available 2 times in str
print(str.find("python")) #Prints the position value of pyhton
print(str.find("jen"))  # Returns -1 as jen is not available in string
print(len(str)) #Prints the length of string

s2 = "Jenifer Sheela"
print(max(s2)) # They return the character with the highest or lowest Unicode (ASCII) value.
# prints the highest value (r)
print(min(s2)) #Prints the lowest value

print(max(s2))  # ➜ 'r' (Unicode 114, highest among characters)
print(min(s2))  # ➜ ' ' (space, Unicode 32, lowest)
print(s2.replace("Sheela", "Paulraj"))

str3 = "Java Hello Hello Python script"
s5 = print(str3.split("Hello")) #Truncates or splits the hello from the string and print in list


