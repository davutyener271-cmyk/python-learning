def get_letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"


grades = []

for i in range(3):
    grades.append(int(input("Grade: ")))

print()

for grade in grades:
    print(f"{grade}: {get_letter(grade)}")

average = sum(grades) / len(grades)

print()
print(f"Average: {average:.1f}")
print(f"Highest: {max(grades)}")
