if False:
    student_info = input("Student information: ")
    exercise_data = input("Exercises completed: ")
else:
    # now this is the False branch, and is never executed
    student_info = "students1.csv"
    exercise_data = "exercises1.csv"
    
    
students={}
with open(student_info) as new_file:
    for line in new_file:
        line =line.replace("\n","")
        parts = line.split(";")
        if parts[0]=="id":
            continue
        students[parts[0]]=parts[1]+" "+parts[2]
print(students)

exercises={}
exercise_list=[]
with open(exercise_data) as new_file:
    for line in new_file:
        line=line.replace("\n","")
        parts = line.split(";")
        if parts[0]=="id":
            continue
        # i=1
        exercise_list.append(parts[1:])
        # while i<len(exercise_list):
        for i in range(len(exercise_list)):
            print(i)
            for k in exercise_list[i]:
                k=int(k)
        
            
print(exercise_list)
        # exercise_data[parts[0]]=exercise_list.append()
print(exercise_data)
        
    