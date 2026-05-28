student={
    "name"  :"Deekshitha",
    "branch":"btech",
    "marks":[60,70,80,80,90]
} 
avg=sum(student["marks"])/5
print(f"Student: {student['name']}")
print(f"Branch: {student['branch']}")
print(f"Average: {avg}")
if avg>=90:
    print("A grade")
elif avg>=75:
    print("B grade")
elif avg>=60:
    print("C grade") 
else:
    print("D grade")
