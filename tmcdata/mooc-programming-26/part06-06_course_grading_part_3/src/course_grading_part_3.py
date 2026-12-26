
if True:
    # this is never executed
    student_info = input("Student information: ")
    exercises_file = input("Exercises completed: ")
    exams_points_file = input("Exams points: ")
else:
    # hard-coded input
    student_info = "students3.csv"
    exercises_file = "exercises3.csv"
    exams_points_file = "exam_points3.csv"

students = {}
with open(student_info) as std_file:
    for line in std_file:
        line = line.strip()
        if line == '':
            continue
        parts = line.split(";")
        if parts[0] == 'id':
            continue
        students[parts[0]] = f'{parts[1]} {parts[2]}'

exercises = {}
with open(exercises_file) as exe_file:
    # data cleaning
    for line in exe_file:
        line = line.strip()
        if line == '':
            continue
        parts = line.split(';')

        # getting data into dictionary
        student_id = parts[0]
        if student_id == 'id':
            continue

        numbers= []
        for exercise in parts[1: ]:
            numbers.append((int(exercise)))

        exercises[student_id] = sum(numbers)

exam_points = {}
with open(exams_points_file) as exams_file:
    # data cleaning
    for line in exams_file:
        line = line.strip()
        if line == '':
            continue
        parts = line.split(';')

        # getting data into dictionary
        student = parts[0]
        if student == 'id':
            continue

        numbers= []
        for exam in parts[1: ]:
            numbers.append((int(exam)))
        exam_points[student] = sum(numbers)

# Student and total number of exercise done

with open(course_info) as course:
    for line in course:
        parts = line.strip().split(':') 
        for part in parts:
            if part[0] =='name':
                course_name = parts[1]
            elif parts[0] == 'study credits':
                study_credits = parts[1]


print(f"{'name':30}{'exec_nbr':<10}{'exec_pts.':<10}{'exm_pts.':<10}{'tot_pts.':<10}{'grade':<10}")
for student, name in students.items():
        exercise_points = exercises[student] // 4
        grade_points = exercise_points + exam_points[student]

        if grade_points >= 28:
            grade = 5
        elif grade_points >= 24:
            grade = 4
        elif grade_points >= 21:
            grade = 3
        elif grade_points >= 18:
            grade = 2
        elif grade_points >= 15:
            grade = 1
        else:
            grade = 0

        print(f"{name:30}{exercises[student]:<10}{exercise_points:<10}{exam_points[student]:<10}{grade_points:<10}{grade:<10}")
