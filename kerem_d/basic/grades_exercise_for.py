
grades = [54 , 55 , 70 , 95]
new_grade = []
for grade in grades:
    if grade < 55 :
        print(f"grade: {grade}, you are failed")
    elif grade >=55 and grade < 90 :
        print(f"grade: {grade}, you are passed with normal grade")
        grade_bonus10 = grade + 10
        print(f"grade after bonus: {grade_bonus10}")
        new_grade.append(grade_bonus10)
    elif grade >= 90 :
        print(f"grade: {grade}, you are passed with excellent grade")
        grade_bonus15 = grade + 15
        print(f"grade after bonus: {grade_bonus15}")
        new_grade.append(grade_bonus15)

print(f"new grades list : {new_grade}")

average_new_grade = sum(new_grade)/len(new_grade)
print(f"new grades average : {average_new_grade}")




