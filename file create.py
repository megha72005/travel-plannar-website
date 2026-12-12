file=open("Student details.txt","x")
file.close()
with open("Student details.txt","w") as file:
    file.write("Name:Megha/n")
    file.write("Name:Anu/n")