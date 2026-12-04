score = float(input("Enter your exam score: "))
age = int(input("Enter your age: "))

minimum_score = 80
maximum_age = 25

if score >= minimum_score and age <= maximum_age:
    print("Congratulations! You qualify for the scholarship.")
else: 
    print("Sorry, you do not met the scholarship requirements.")

