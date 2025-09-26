""" Tuple - Collection of elements of any python data type
Similar to list
Tuple syntax - stores values in () whereas List stores values in []
Tuple is Immutable - Once values are assigned, it can't be changed or reorder"""

name = ("Java", 123123, "Python", 12.34, "Python")
print(f"Tuple is {name}")

score = (100,90,80,700)
print(f"Tuple of score is {score}")
print(score[2]) # Prints the 2nd index of score
#print(score[4])  #Throws tuple out of index range error

print(name[-2]) # Prints the index value from reverse order

print(name.count("Python")) #Prints how many time python is available in the tuple o/p=2

'''Immutable Eg:
score = (100,90,80,700)
score[1] = 99 # Tuple value cannot be modified so will throw tuple' object does not support item assignment
print(score)
'''

del score #Delete the tuple values of score

#concatenation of tuples
n1 = (1,2,3)
n2 = (4,5,6)
n3 = print(f"Concatenating tuples: ", n1+n2)
print(n3)
print(n1*2) #prints the value of n1 2 times
n4= len(name)
print("Length of name tuple is : ", n4)

#Range slice
n3 = (3,4,5,6)
print(n3[1:2]) #Prints the index value from 1st index till 2nd index (n-1) o/p (4,)

'''
name1 = ("Java", 123123, "Python", 12.34, "Python")
print(max(name1)) #Throws Python cannot compare a string with an integer or float:
'''
name1 = ("Java", "ABC", "Python","Dotnet")
print(max(name1))        #Prints Python based on the max alphabetical order
print(min(name1)) #Prints ABC