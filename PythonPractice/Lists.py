""" Lists are Mutable
Mutable means Contents of Lists can be changed """

a= [10,20,30,"abc",12.4]
print(a) #Prints all the values of a
print(a[2]) #Prints the 2nd index value

"""Slicing - Slicing lets you extract a portion of a string (or list, tuple, etc.)
sequence[start:stop:step]
"""

print(a[-1]) #Prints the 1st value of the list in reverse order

#concatenate the list
print(a + [1,2,3])

n = [2,4,6]
n[1] = 8
print(n)

#append - add the value to the end of the list
print(n.append(100))

name = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
print(name)
print(len(name)) #Prints the length of list
print(name[2:5]) #Print value from 2nd index till 4th index (n-1)
print(name[2:]) # Prints the value from 2nd index till the end
print(name[:2]) #Prints the value from 0th index till 1st index (n-1)
print(name[::2]) # sequence[start:stop:step] Start to end, step of 2. Picks every 2nd item: ['a', 'c', 'e', 'g', 'i']
print(name[::-1]) #Reverses the list

''' Empty the list'''
name[:] = []
print(name)

#Nested List

b = ['a', 'b','c']
c = [1,2,3]
x = [b,c]
print(x) #Prints the nested lists
print(x[0])
print(x[0][1]) # Prints the 1st value of 0th index

