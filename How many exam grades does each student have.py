examNum = int(input("How many exam grades does each student have? "))

total = 0

for i in range(examNum):
    grade = float(input( "Exam  " + str(i+1) + ": "))
    total = total + grade

average = total / examNum

print("The average is: %.2f"%average)
    

stud2 =input("Enter exam grades for another student(Y/N)?")

while stud2.upper()=='Y':
    total =0
    for i in range(examNum):
            grade = float(input( "Exam  " + str(i+1) + ": "))
            total = total + grade

    average = total / examNum

    print("The average is: %.2f"%average)

    stud2 =input("Enter exam grades for another student(Y/N)?")
    
        
    