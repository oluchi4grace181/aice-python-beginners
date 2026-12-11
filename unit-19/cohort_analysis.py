cohort = [
    {"name": "Amina", "score": 84},
    {"name": "Chidi", "score": 91},
    {"name": "Grace", "score": 76},
    {"name": "Kwame", "score": 88},
    {"name": "Maya", "score": 95},
]

total = 0
for person in cohort:
    total += person["score"]

average = total / len(cohort)
sorted_cohort = sorted(cohort, key=lambda person: person["name"])

print("Number of people:", len(cohort))
print("Total score:", total)
print("Average score:", average)
print("Names sorted alphabetically:", [person["name"] for person in sorted_cohort])
