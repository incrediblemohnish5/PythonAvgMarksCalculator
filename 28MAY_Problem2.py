print("AVERAGE MARKS CALCULATOR")

def avg(l):
    return sum(l)/len(l)


record=[]
x="y"

while x=="y":

    marks=float(input("Enter marks of student"))
    record.append(marks)
    x=input("do you want to enter any more records? (y/n)")

print(record)
print("The average marks of student is,", avg(record))
