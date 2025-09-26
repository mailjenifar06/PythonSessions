#While loop
count = 0
while (count<3):
    print("Hello world")
    count = count + 1
    print("----------")

num=0
while(num<3):
    print("Hello number")
    num = num+1
else:
    print("Hello again")
print("----------")

#For loop
marks = [100,99,88,78]
for m in marks:
    print(m)

str = "I Love you"
for s in str:
    print(s)
print("----------")

#for loop using range
list = ["Jenifar", "sheela", "Paulraj"]

for l in range(len(list)):
    print(list[l])
print("----------")

#for loop with else
country = ["USA", "UK", "India"]
for index in range(len(country)):
    print(country[index])

else:
    print("The country list is over")

print("----------")

#for loop with else
city = ["PA", "NYC", "NJ"]
for index in range(2): #if range is -4 then it prints the else part
    print(city[index])  #Prints the 0th and 1st index value PA, NYC, The city list is over

else:
    print("The city list is over")

print("----------")

#Nested for loop
for i in range(1,5):
    for j in range(i):
        print(i, j)
    print()