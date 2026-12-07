# Student scores
scores = [85, 72, 45, 90, 55, 68]

# Initialize accumulators
total = 0
passed = 0
failed = 0

print("STUDENT PERFORMANCE ANALYSER")
print("----------------------")

# Process each student's score
for score in scores:
    total += score

if score >= 70:
    grade = "A"
elif score >= 60:
    grade = "B"
elif score >= 50:
    grade = "C"
elif score >= 45:
    grade = "D"
else:
    grade = "F"


if score >= 50:
    passed += 1
else:
    failed += 1

print(f"Score: {score} | Grade: {grade}")

# calculate average
average = total / len(scores)

# Display results
print("\nPERFORMANCE SUMMARY")
print("--------------------------")
print(f"Total students: {len(scores)}")
print(f"Passed students: {passed}")
print(f"Failed students: {failed}")
print(f"Average score: {average:.2f}")
