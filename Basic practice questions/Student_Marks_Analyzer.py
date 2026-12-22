data={}
subjects=("Maths","Science","Computer Science")
for students in range(1,4):
    name=input("enter student name: ")
    marks={}
    for subject in subjects:
        marks[subject]=int(input(f"Enter marks for {subject} between 0 and 100: "))
    data[name]=marks
for name, marks in data.items():
    total=sum(marks.values())
    marks["Total"]=total
    percentage=(total/300)*100
    marks["Percentage"]=percentage
    if marks["Percentage"]>=90:
        marks["Grade"]="A"
    elif marks["Percentage"]>=80:
        marks["Grade"]="B"  
    elif marks["Percentage"]>=70:
        marks["Grade"]="C"
    elif marks["Percentage"]>=60:
        marks["Grade"]="D"
    else:
        marks["Grade"]="F"
print("\nStudent Marks Analysis:")
highest_percentage=0
topper=""
for name, marks in data.items():
    if marks["Percentage"]>highest_percentage:
        highest_percentage=marks["Percentage"]
        topper=name
print(f"\nTopper: {topper} with {highest_percentage:.2f}%")
for name, marks in data.items():
    if marks["Percentage"]>75:
        print(f"{name} has scored more than 75% with {marks['Percentage']:.2f}%")
unique_grades=set()
for name, marks in data.items():
    unique_grades.add(marks["Grade"])
print("Unique Grades: ",unique_grades)