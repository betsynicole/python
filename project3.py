print("-------------------")
print("SCHOOL REGISTRATION SYSTEM")
print("--------------------")
students=[]



while True:
    print("--------REGISTER STUDENT---------")
    print("1.Register student")
    print("2.View students")
    print("3.Exit")

    choice=input("choose an option")
    if choice=="1":
        name=input("Enter student name: ")
        age=int(input("Enter student age: "))
        phone=int(input("Enter phone number: "))
        course=input("Enter course: ")
        student={
            "name": name,
            "age": age,
            "phone": phone,
            "course":course
        }
        students.append(student)
        print("Student register successful!")
    elif choice=="2":
        for student in students:
            print("------------")
            print("name",student["name"])
            print("age", student["age"])
            print("phone",student["phone"])
            print("course",student["course"])
    elif choice=="3":
        print("student register successfully!")









