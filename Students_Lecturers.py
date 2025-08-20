class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def __str__(self):
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: {self.get_average_grade()}\n"
            f'Курсы в процессе изучения: {", ".join(self.courses_in_progress)}\n'
            f'Завершенные курсы: {", ".join(self.finished_courses)}\n'
        )

    def get_average_grade(self):
        if self.grades:
            total_sum = 0
            total_count = 0
            for grades in self.grades.values():
                total_sum += sum(grades)
                total_count += len(grades)
            return total_sum / total_count
        else:
            return 0

    def rate_lecture(self, lecturer, course, grade):
        if (
            (course in self.courses_in_progress or course in self.finished_courses)
            and isinstance(lecturer, Lecturer)
            and course in lecturer.courses_attached
        ):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return "Ошибка"


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"Имя: {self.name}\n{self.surname}"


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.courses_attached = []
        self.grades = {}

    def __str__(self):
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за лекции: {self.get_average_grade()}"
        )

    def get_average_grade(self):
        if self.grades:
            total_sum = 0
            total_count = 0
            for grades in self.grades.values():
                total_sum += sum(grades)
                total_count += len(grades)
            return total_sum / total_count
        else:
            return 0


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")

    def rate_hw(self, student, course, grade):
        if (
            isinstance(student, Student)
            and course in self.courses_attached
            and course in student.courses_in_progress
        ):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return "Ошибка"


def get_average_students_grade(student_list, course_name):
    total_sum = 0
    count = 0
    for student in student_list:
        if course_name in student.grades:
            total_sum += sum(student.grades[course_name])
            count += len(student.grades[course_name])
    if count == 0:
        return "Ошибка. Оценки по данному курсу отсутствуют"
    return total_sum / count


def get_average_lecturer_grade(lecturer_list, course_name):
    total_sum = 0
    count = 0
    for lecturer in lecturer_list:
        if course_name in lecturer.grades:
            total_sum += sum(lecturer.grades[course_name])
            count += len(lecturer.grades[course_name])
    if count == 0:
        return "Ошибка. Оценки по данному курсу отсутствуют"
    return total_sum / count



# region Создание студентов
student_1 = Student("Иван", "Иванов", "male")
student_2 = Student("Алена", "Петрова", "female")
# endregion

# region Проверка добавления курсов
student_1.courses_in_progress += ["Git", "Java"]
student_1.finished_courses.append("Python")

student_2.courses_in_progress += ["Python", "Git"]
student_2.finished_courses += ["Java"]
# endregion

# region Создание лекторов и добавление курсов
lecturer_1 = Lecturer("Арсений", "Семенов")
lecturer_2 = Lecturer("Мария", "Волостнова")

lecturer_1.courses_attached = ["Python", "Git"]
lecturer_2.courses_attached = ["Git", "Java"]
# endregion

# region Создание ревьюеров и добавление курсов
reviewer_1 = Reviewer("Петр", "Смирнов")
reviewer_2 = Reviewer("Ольга", "Комарова")

reviewer_1.courses_attached = ["Git", "Python"]
reviewer_2.courses_attached = ["Java"]
# endregion

# region Проверка выставления оценок лекторам через студентов
res1 = student_1.rate_lecture(lecturer_1, "Git", 6)  # Оценка добавится
res2 = student_1.rate_lecture(lecturer_1, "Python", 9)  # Оценка добавится
res3 = student_1.rate_lecture(lecturer_2, "Git", 9)  # Оценка добавится
res4 = student_2.rate_lecture(lecturer_2, "Java", 8)  # Оценка добавится
res5 = student_2.rate_lecture(lecturer_2, "Python", 10)  # Ошибка (курс не у студента)
# endregion

# print(lecturer_1.grades)
# print(lecturer_2.grades)

# region Проверка выставления оценок студентам через ревьюеров
res6 = reviewer_1.rate_hw(student_1, "Git", 6)  # Оценка добавится
res7 = reviewer_1.rate_hw(student_1, "Python", 9) # Оценка не добавится. Курс не в процессе изучения
res8 =  reviewer_2.rate_hw(student_1, "Java", 8) # Оценка добавится
res9 = reviewer_2.rate_hw(student_1, "Python", 10) #Оценка не добавитсяю. Ревьювер не курирует данный курс
res10 = reviewer_1.rate_hw(student_2, "Git", 10)
# endregion

# # Проверка сравнения средних баллов студентов
# print(student_1.get_average_grade() == student_2.get_average_grade()) # False
# print(student_1.get_average_grade() < student_2.get_average_grade()) #True

# Проверка сравнения средних баллов лекторов
# print(lecturer_1.get_average_grade() < lecturer_2.get_average_grade()) #True
# print(lecturer_2.get_average_grade() == lecturer_1.get_average_grade()) #False

# Проверка метода __str__ у классов
# print(student_1.__str__())
# print(lecturer_1.__str__())
# print(reviewer_1.__str__())

# Проверка метода get_average_students_grade
# student_list = [student_1, student_2]
# print(get_average_students_grade(student_list, "Python")) # Ошибка
# print(get_average_students_grade(student_list, "Git")) # 6.0
# print(get_average_students_grade(student_list, "Java")) # 8.0

# Проверка метода get_average_lecturer_grade
# lecturer_list = [lecturer_1, lecturer_2]
# print(get_average_lecturer_grade(lecturer_list, "Python"))
# print(get_average_lecturer_grade(lecturer_list, "Java"))
# print(get_average_lecturer_grade(lecturer_list, "Git"))
