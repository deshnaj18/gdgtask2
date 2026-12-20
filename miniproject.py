#mini project
 
def accept():
    d={}
    d["name"]=input("Enter name: ")
    d["age"]=int(input("Enter age: "))    
    d["rollno"]=int(input("Enter roll number: "))
    d["marks"]=eval(input("Enter the marks of three subjects: "))
    return d 

def readfile():
    students={}
    f=open("students.txt","r")
    id=0
    for line in f:
        d=eval(line.strip())
        students[id]=d
        id=id+1
    f.close()
    return students

students=readfile()
f=open("students.txt","a")
id=0
while True:
    ch=int(input("Enter your choice: 1.Add Student 2.View Students 3.Search Student 4.Calculate Average 5.Exit"))
    if ch==1:
        d=accept()
        id = max(students.keys()) + 1
        print(id)
        students[id]=d
        f.write(str(d)+"\n")
    elif ch==2:
        print("ID:", id)
        print("Students:", students)
        for i in students:
            for values in students[i].values():
                print(values)   
    elif ch==3:
        search=int(input("Enter the roll number to search: "))
        for i in students:
            if students[i]["rollno"]==search:
                print(students[i])
                q=0
            else:
                q=1
        if q==1:
            print("Student not found")
    elif ch==4:
        for i in students:
            sum=0
            for marks in students[i]["marks"]:
                sum+=marks
            average=sum/3
            print("Average marks for", students[i]["name"], ":", average)
    elif ch==5:
        f.close()
        break
