file=open("Students.txt","x")
file.close()
with open("Students.txt","w")as file:
    file.write("Name:Anurudh\n")
    file.write("Age:20\n")
    file.write("Course:Python\n")
print("Student Details Saved")
with open("Students.txt","r")as file:
    print("\n Student Details:")
    print(file.read())
with open("Students.txt","a")as file:
    file.write("City:Chennai\n")
print("City Added Successfully")
with open("Students.txt","r")as file:
    print("\n Updated Details:")
    print(file.read())