n=int(input("Enter the number of students : "))
data=[]
for i in range(n):
    student={}
    name=input("Enter the name of student : ")
    student["name"]=name
    attendance_status=input("Enter the attendance status (Present/Absent) : ").lower()  
    student["attendance_status"]=attendance_status
    data.append(student)
print("Total number of students : ", n)
present=0
absent=0
for student in data:
    if student["attendance_status"]=="present":
        present+=1
    elif student["attendance_status"]=="absent":
        absent+=1
print("Number of present students : ", present)
print("Number of absent students : ", absent)
attendance_percentage=(present/n)*100
print("Attendance percentage : ", attendance_percentage, "%")
absent_students=[]
for student in data:
    if student["attendance_status"]=="absent":
        absent_students.append(student["name"])
print("List of absent students : ", absent_students)
if attendance_percentage<75:
    print("Class attendance is below 75%.")
else:
    print("Class attendance is satisfactory.")