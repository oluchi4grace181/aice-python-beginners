# Creating a dictionary
student = {
    "name": "Oluchi",
    "age": 22,
    "course": "Python"
}

# Adding two new keys
student["country"] = "Nigeria"
student["grade"] = "A"

# Updating an existing key
student["age"] = 23

# Checking whether a key exists before accessing it
if "name" in student:
    print("Student Name:", student["name"])
else:
    print("Name not found")

# Removing a key using pop()
removed_grade = student.pop("grade")
print("Removed Grade:", removed_grade)

# Displaying the updated dictionary
print("\nUpdated Student Information:")
print(student)
