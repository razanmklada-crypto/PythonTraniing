def grade_if(grade):
    if grade < 55:
        print(f"grade: {grade}, you are failed")
        return grade

    elif grade >= 55 and grade < 90:
        print(f"grade: {grade}, you are passed with normal grade")
        grade_bonus10 = grade + 10
        return grade_bonus10

    elif grade >= 90:
        print(f"grade: {grade}, you are passed with excellent grade")
        grade_bonus15 = grade + 15
        return grade_bonus15


def grade_calculator(new_grades):
    total = sum(new_grades)
    average = total / len(new_grades)
    return average


grades = [54, 55, 70, 95]
new_grades = []

for grade in grades:
    new_grade = grade_if(grade)
    new_grades.append(new_grade)
average = grade_calculator(new_grades)
print(f"new grades average : {average}")
print("Average calculation completed successfully")