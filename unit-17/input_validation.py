# Input validation
score = float(input("Enter your score (0-100): "))

while score < 0 or score > 100:print("Invalid score! please enter a score between 0 and 100.")
score = float(input("Enter your score (0-100): "))

print(f"Valid score received: {score}")
print("Your score has been accepted!")
