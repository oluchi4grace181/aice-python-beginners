# Creating a nested dictionary with three student records
students = {
    "student1": {
        "name": "Oluchi",
        "score": 85,
        "country": "Nigeria"
    },
    "student2": {
        "name": "Chika",
        "score": 72,
        "country": "Ghana"
    },
    "student3": {
        "name": "Ada",
        "score": 90,
        "country": "Kenya"
    }
}

# Initialize the running total
total_score = 0

# Loop through the nested dictionary
print("STUDENT PERFORMANCE REPORT")
print("----------------------------")

for student_id, details in students.items():
    name = details["name"]
    score = details["score"]
    country = details["country"]

    # Add each score to the running total
    total_score += score

    # Print formatted student information
    print(f"{student_id}: {name} | Score: {score} | Country: {country}")

# Display the summary
print("\nTOTAL SCORE REPORT")
print("----------------------------")
print(f"Total students: {len(students)}")
print(f"Total scores: {total_score}")
print(f"Average score: {total_score / len(students):.2f}")
