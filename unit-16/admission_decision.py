age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA: "))
laptop = input("Do you have a laptop? (yes/no): ").strip().lower()

laptop_status = "Available" if laptop == "yes" else "Not available"

print("\n--- Smart Admission Portal ---")
print(f"Age: {age}")
print(f"GPA:{gpa}")
print(f"Laptop: {laptop_status}")

if age >= 16 and gpa >= 3.5 and laptop == "yes":
    print("Admission Decision: Congratulations! You are fully admitted.")

elif age >= 16 and gpa >= 3.0 and ( laptop == "yes" or laptop == "no"):
    print("Admission Decision: Conditional admission. Please meet the remaining requirements.")

else:
    print("Admission Decision: Sorry, you do not qualify for admission.")

