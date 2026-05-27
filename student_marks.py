def student_marks():
    marks = []
    for i in range(5):
        m = int(input(f"Subject {i+1} mark: "))
        marks.append(m)
    
    avg = sum(marks) / 5
    print(f"average:{avg}")
    print(f"high_marks:{max(marks)}")
    print(f"lower_marks:{min(marks)}")
    if avg>=40:
        print("pass")
    else:
        print("fail")
student_marks()
