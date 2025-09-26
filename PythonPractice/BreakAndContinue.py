name = "Jenifar"
for n in name:
    print(n)
    if(n=="i"):
        break #Breaks the loop after reaching the "i" from name string

name = "Jenifar"
for n in name:
    print(n)
    if(n=="i"):
        continue #continue the loop even after reaching the "i" from name string
print("--------------------")
list = ["Jenifar", "Sheela", "Paulraj", "Fiona"]
for l in range(len(list)):
    print(list[l])
    if list[l]=="Paulraj":
        break
