marks=int(input("Enter student marks: "))

if marks >=0 and marks<=30:
    print("failed")

elif marks>=31 and marks<=50:
    print("below average")
elif marks>=51 and marks<=60:
    print("average")
elif marks>=61 and marks <=79:
    print("above average")
elif marks>=80 and marks<=100:
    print("excellent")
else:
    print("invalid marks")