students = []

while True: 

    while True:
        student_id = input("Enter student ID (9 digits): ").strip()

        if not student_id.isdigit():
            print("ID must contain only numbers.")
            continue

        if len(student_id) != 9:
            print("ID must be 9 digits.")
            continue

        if "000" in student_id:
            print("ID cannot contain '000'.")
            continue

        break

   
    name = input("Enter student's name: ")

    age = int(input("Enter student's age: "))

    gpa = float(input("Enter student's GPA: "))

    major = input("Enter student's major: ")

    full_time = input("Is the student full time? (yes/no): ").lower()

    is_full_time = full_time in ("yes", "y")

    
    if gpa >= 3.5:
        label = "Honors"
    elif gpa >= 3.0:
        label = "Good Standing"
    elif gpa >= 2.0:
        label = "Academic Warning"
    else:
        label = "Failing"

    
    student = {
        "student_id": student_id,
        "name": name,
        "age": age,
        "gpa": gpa,
        "major": major,
        "full_time": is_full_time,
        "label": label
    }

    save = input("Add this student to the list? (y/n): ").strip().lower()
    if save in ("y", "yes"):
        students.append(student)
        print("Student added.")
    else:
        print("Student not added.")

    again = input("Enter another student? (y/n): ").strip().lower()
    if again not in ("y", "yes"):
        break

print("\nFinal Student List:")
print("-" * 40)
for i, s in enumerate(students, start=1):
    print(f"Student #{i}")
    print(f"  ID: {s['student_id']}")
    print(f"  Name: {s['name']}")
    print(f"  Age: {s['age']}")
    print(f"  GPA: {s['gpa']:.2f}")
    print(f"  Major: {s['major']}")
    print(f"  Full Time: {s['full_time']}")
    print(f"  Status: {s['label']}")
    print("-" * 40)