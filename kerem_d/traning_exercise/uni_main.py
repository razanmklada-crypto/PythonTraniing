from kerem_d.traning_exercise.lecturer import Lecturer
from kerem_d.traning_exercise.student import Student

razan_student = Student("Razan" , 18)
celen_student = Student("Celen" , 19)
sulaf_student = Student("Sulaf" , 18)


kobi_lecturer = Lecturer("Kobi" , "Python")


razan_grade = razan_student.average_grade("razan" , [100 , 92 , 95 , 89])
celen_grade = celen_student.average_grade("celen" , [90 , 75 , 56 , 67])
sulaf_grade = sulaf_student.average_grade("sulaf" , [80 , 94 , 100 , 88])
kobi_lecturer.average_stud_grade(grade_1=razan_grade, grade_2=celen_grade)


kobi_lecturer.average_calc_by_list(student_list=[razan_grade, celen_grade , sulaf_grade])
