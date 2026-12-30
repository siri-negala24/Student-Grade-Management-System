import math
print("==== STUDENT GRADE MANAGEMENT SYSTEM ====")

def calculate_result(marks):
    total=sum(marks)
    avg=total/len(marks)
    return total,avg
def calculate_grade(average):
    if(average>=90):
        return "A"
    elif(average>=75):
        return "B"
    elif(average>=60):
        return "C"
    elif(average>=40):
        return "D"
    else:
        return "F"
def check_result(marks):
    for mark in marks:
        if mark<40:
            return "FAIL"
    return "PASS"
while True:
    student_name=input("Enter Student Name:")
    while True:
        try:
            num_subjects=int(input("Enter Number of Subjects:"))
            if num_subjects<=0:
                print("Please Enter a valid number of  subjects.")
                continue
            break
        except ValueError:
            print("Invalid Input! Please enter a whole number.")
    marks=[]
    for i in range(num_subjects):
        while True:
            try:
                values=float(input(f"Enter Subject {i+1} Marks:"))
                if math.isfinite(values) and 0<=values<=100:
                    marks.append(values)
                    break
                else:
                    print("Invalid Marks! Enter marks between 0 to 100")
            except ValueError:
                print("Invalid Input! Please enter a numeric value.")
    total,avg=calculate_result(marks)
    grade=calculate_grade(avg)
    status=check_result(marks)

    print("\n======STUDENT RESULT=====")
    print("Student Name:",student_name)
    print("Student Marks:",marks)
    print("Total Marks:",total)
    print("Average=",avg)
    print("Percentage=",avg,"%")
    print("Grade=",grade)
    print("Status:",status)
    print("=====================")
    while True:
        next_student=input("Do you want to enter another student?(Yes/No):").strip().lower()
        if next_student=="yes":
            break
        elif next_student=="no":
            print("THANK YOU FOR CHOOSING STUDENT GRADE MANAGEMENT SYSTEM")
            break
        else:
            print("Invalid choice! Please enter Yes or No")

    if next_student=="no":
        break




    
