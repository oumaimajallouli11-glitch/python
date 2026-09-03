from operator import sub


print ("student grade calculator")
print("--------------------------")

name = input("Enter your name: ")
subject = input("Enter number of subjects: ")

max_marks = float(input("Enter maximum marks for each subject: "))

Total = int(subject) * max_marks 

S = 0

for i in range(int(subject)):
    marks = float(input(f"Enter marks of subject {i+1}: "))
    S += marks 

percent = (S * 100) / Total

if (percent >=90):
    grade = "A+"
elif (percent >=80):
    grade = "A"
elif (percent >=70):
    grade = "B"
elif (percent >=60):
    grade ="C"
elif (percent >=50):
    grade = "D"
else:
    grade= "F"
    
print(f"Student: {name}")
print(f"Total Marks: {S}")
print(f"Percentage: {percent:.2f}%")
print(f"Grade: {grade}")