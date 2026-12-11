languages = ["Python", "JavaScript", "Java", "C++", "Ruby", "Go", "Rust"]

print("First item (positive index):", languages[0])
print("First item (negative index):", languages[-len(languages)])
print("Last item (positive index):", languages[len(languages) - 1])
print("Last item (negative index):", languages[-1])

print("First three:", languages[:3])
print("Last three:", languages[-3:])
print("Reversed copy:", languages[::-1])
