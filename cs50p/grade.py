def get_letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

for i in range(3):
    score = int(input("Grade: "))
    print(get_letter(score))