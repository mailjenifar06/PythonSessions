"""Set is a collection of different data
Set can perform different mathematical operations
Set do not store objects in an orderly fashion and not index based
Set do not store duplicate elements
Syntax - Use {}
"""
s1 = {100, "Tom", 12.12, True}
s2 = {1,2,1,2,4,3,4,5,6,7}
print(s2)      # Print only unique value and does not print duplicate value
print(s1)

#set() - Set function
s3 = set("python")
print(s3) # Prints the string as set object as {'t', 'o', 'y', 'h', 'n', 'p'}
s4 = set([10,20,20,30,40])    #prints the list in set format [10, 20, 20, 30, 40]
print(s4)
s5  = set((31,21,32,12))
print(s5)    #prints the tuple in set format {32, 12, 21, 31}

#While creating set object List and Dictionaries are not allowed. Allows numbers, string and tuple"""
set1 = {(1,4,6),3,4}
print(set1)

'''
set2 = {[10,20,30]}
print(s2)   #throws unhashable type: 'list' as list are not allowed in set object   '''

#set operations.- Union,Intersection, difference etc..
#union  (|)     Combines both the sets and prints the value. Does not print duplicate value
p1={1,2,3}
p2={3,4,5,6,7}
print(p1|p2)
print("Union is ",p1.union (p2))
#Intersection(&) - Prints the common value from both sets
print("Intersection is ", p1.intersection(p2))
print(p1&p2)
#Difference(-)  Prints the difference value from 1st set
print("difference is ", p1.difference(p2)) #- Prints the difference value from 1st set p1
print(p2-p1)       #Prints the difference value from p2
#Symmetric difference ^   - Removes the common element and prints the other elements
print("Symmetric diff " , p1.symmetric_difference(p2))  #Prints by ignoring the common value
print(p2^p1)

#Set inbuild methods
#add()
n1={1,2,3}
n2={5,6}
n1.add (4)
print(n1)

#update()
n1.update(("Jen",2))
print(n1)

#clear()
n1.clear()  #Prints the blank set
print(n1) #Prints set()

#copy()
l1= {"name", "Age"}
l2 = l1.copy()
print(l1)

#discard()
l3 = {1,2,3,4}
l3.discard(3)
print(l3)      #removes 3 and print the other elements

#remove()    - When an element not available in set is removed then error will be thrown
m1 = {3,4,5,6}
m1.remove(3)
print(m1)    #Prints {4,5,6}
m1.remove(10)
print(m1)   #Throws error as 10 is not available to be removed from set



