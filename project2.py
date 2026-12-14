name=input("Enter student name: ")
marks=int(input("Enter student marks: "))

if marks >=0 and marks<=30:
    print("-------student result--------")
    print("student name: ",name)
    print("grade: E")
    print("------------------")
    print("Thank you!")
elif marks>=31 and marks<=50:
    print("-------student result--------")
    print("student name",name)
    print("grade: D")
    print("-----------------------")
    print("Thank you!")
elif marks>=51 and marks<=60:
    print("--------student result--------")
    print("student name",name)
    print("grade: C")
    print("-----------------------")
    print("Thank you!")
elif marks>=61 and marks<=79:
    print("--------student result---------")
    print("student name",name)
    print("grade: B")
    print("-----------------")
    print("Thank you!")
elif marks>=80 and marks<=100:
    print("--------student result--------")
    print("student name",name)
    print("grade: A")
    print("-----------------")
    ("Thank you!")



