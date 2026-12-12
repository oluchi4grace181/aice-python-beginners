# Creating a dictionary with five key-value pairs
student = {
    "name": "Oluchi",
    "age": 22,
    "country": "Nigeria",
    "course": "Python Programming",
    "grade": "A"
}

# Looping through the dictionary using items()
print("STUDENT DETAILS")
print("------------------------")

for key, value in student.items():
    print(f"{key.capitalize()}: {value}")
