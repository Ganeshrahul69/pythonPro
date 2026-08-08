import pandas as pd 
from sklearn import tree 
df = pd.read_csv("student_details.csv")
x=df[["Hours_Studied","Attendance","Previous_Marks","Assignments"]]
y=df[["Result"]]
classifier = tree.DecisionTreeClassifier()
classifier.fit(x,y)
hours = int(input("Enter hours: "))
attendance = int(input("Enter your attendance: "))
marks = int(input("Enter previous marks: "))
assignments =int(input("Enter assignments: "))
new_student = pd.DataFrame({
"Hours_Studied": [hours],
"Attendance": [attendance],
"Previous_Marks": [marks],
"Assignments": [assignments]
})
prediction = classifier.predict(new_student)
print(prediction)
pre_another= input("Do you want to predict another student? (y/n)")
while pre_another =="y" or pre_another=="Y":
    hours = int(input("Enter hours: "))
    attendance = int(input("Enter your attendance: "))
    marks = int(input("Enter previous marks: "))
    assignments =int(input("Enter assignments: "))
    new_student = pd.DataFrame({
    "Hours_Studied": [hours],
    "Attendance": [attendance],
    "Previous_Marks": [marks],
    "Assignments": [assignments]
})
    prediction = classifier.predict(new_student)
    print(prediction)
    pre_another= input("Do you want to predict another student? (y/n)")