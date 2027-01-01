def get_letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"


students = {}
for i in range(3):
    name = input("Student name: ")
    grade = int(input("Grade: "))
    students[name] = grade
print()
for name, grade in students.items():
    print(f"{name}: {grade} ({get_letter(grade)})")
