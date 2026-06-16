students = []
n = int(input("Enter number of students: "))
for i in range(n):
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))
    students.append([name, marks])

with open("student.txt","w") as f:
    for student in students:
        f.write(str(students) + "\n")
print("data Written")

with open("student.txt","r") as f:
   content = f.read()
   print(content)

   
