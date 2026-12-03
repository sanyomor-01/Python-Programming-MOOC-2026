student_info = input("Student information: ")
exercise_data = input("Exercises completed: ")
exams_data = input("Exam points: ")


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

exercise_info = {}
with open(exercise_data) as exe_file:
    # data cleaning
    for line in exe_file:
        line = line.strip()
        if line == '':
            continue
        parts = line.split(';')

        # getting data into dictionary
        id = parts[0]
        if id == 'id':
            continue

        exercise_info[id] = []
        for exercise in parts[1: ]:
            exercise_info[id].append(int(exercise))

exams_points = {}
with open(exams_data) as exam_point:
    for line in exam_point:
        line = line.strip()

        if line == '':
            continue
        parts = line.split(';')

        # storing data into the exam_point dictionary
        id = parts[0]
        if id == 'id':
            continue
        exams_points[id] = []
        for point in parts[1: ]:
            exams_points[id].append(int(point))

# Student and total number of exercise done
for id, name in students.items():
    if id in exercise_info:
        total_exam_point = 0
        for number in exercise_info[id]:
            total_exam_point += number

        print(f'{name} {total_exam_point}')
    