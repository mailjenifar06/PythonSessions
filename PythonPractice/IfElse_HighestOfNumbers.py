#Program to find highest of 4 numbers

a=1000
b=8000
c=6000
d=5000

if a>b and a>c and a>d:
    print("a is the highest number")
elif b>a and b>c and b>d:
    print("b is the highest number")
elif c>a and c>b and c>d:
    print("c is the highest number")
else:
    print("d is the highest number")

#Programt to input from command line and perform calculation using nested If

total = int(input("Enter total value: "))

if total <100:
    total = total+20
elif (total>100 and total <=500):
    total = total +50
else:
    total = total+30
print(total)
print ("Total is = " +str(total))
print("Total is: ",total)
print(f"Total is {total}")
print(f'{"total is "}{total}')

