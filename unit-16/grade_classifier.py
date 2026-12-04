score = float(input("Enter the student's exam score: "))

if score >= 80:
    grade = "A"
elif score >= 70:
    grade = "B"
elif score >= 60:
    grade = "C"
elif score >= 50:
    grade = "D"
else: 
    grade = "F"

print(f"The student's final grade is: {grade}")

