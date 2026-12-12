# Creating a dictionary describing a student
student = {
    "name": "Oluchi",
    "age": 22,
    "country": "Nigeria",
    "course": "Python Programming",
    "level": "Beginner"
}

# Accessing values using keys
print("Student Information")
print("Name:", student["name"])
print("Age:", student["age"])
print("Country:", student["country"])

# Using get() to access a missing key safely
email = student.get("email", "Email not provided")
print("Email:", email)
