def get_valid_grade(subject):
      
    while True:
        try:
            grade = float(input(f"Enter {subject} grade: "))

            if 0 <= grade <= 100:
                return grade
            else:
                print("Grade must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

def is_valid_name(name):
    return name.strip() != "" and not any(char.isdigit() for char in name)       

def is_valid_section(section):
    return len(section) == 3 and section[:2].isdigit() and section[2].isalpha()      

def student_exists(students, name, section):
    for student in students:
        if student["name"].lower() == name.lower() and student["section"].lower() == section.lower():
            return True

    return False

def calculate_average(student):
    total = (
        student["spanish"]
        + student["english"]
        + student["social_studies"]
        + student["science"]
    )

    return total / 4

def show_student_average(students):
    if not students:
        print("No students registered.")
        return

    for student in students:
        average = calculate_average(student)
        print(f"{student['name']} - Average: {average:.2f}")

def show_top_three(students):
    if not students:
        print("No students registered.")
        return

    sorted_students = sorted(
        students,
        key=calculate_average,
        reverse=True
    )

    print("Top 3 students:")

    for student in sorted_students[:3]:
        average = calculate_average(student)
        print(f"{student['name']} - Average: {average:.2f}")        

def register_student(students):

    while True:
        name = input("Enter student name: ")

        if is_valid_name(name):
            break
        else:
             print("Invalid name. Do not leave it empty or use numbers.")

   
    while True:
        section = input("Enter student section: ")

        if not is_valid_section(section):
            print("Invalid section. Use a format like 11B.")

        elif student_exists(students, name, section):
            print("Student already exists.")

        else:
            break

    spanish = get_valid_grade("Spanish")
    english = get_valid_grade("English")
    social_studies = get_valid_grade("Social Studies")
    science = get_valid_grade("Science")

    student = {
        "name": name,
        "section": section,
        "spanish": spanish,
        "english": english,
        "social_studies": social_studies,
        "science": science
    }

    students.append(student)

    print("Student registered successfully!")


def show_students(students):
    if not students:
        print("No students registered.")
        return

    for student in students:
        print(f"Name: {student['name']}")
        print(f"Section: {student['section']}")
        print(f"Spanish: {student['spanish']}")
        print(f"English: {student['english']}")
        print(f"Social Studies: {student['social_studies']}")
        print(f"Science: {student['science']}")
        print("--------------------------")


def calculate_general_average(students):
    if not students:
        print("No students registered.")
        return

    total = 0

    for student in students:
        total += calculate_average(student)

    general_average = total / len(students)
    print(f"General average: {general_average:.2f}")


def delete_student(students):
    if not students:
        print("No students registered.")
        return

    name = input("Enter student name: ")
    section = input("Enter student section: ")

    if not student_exists(students, name, section):
        print("Student not found.")
        return

    while True:
        confirmation = input(
            "Are you sure you want to delete this student? (yes/no): "
        ).lower().strip()

        if confirmation == "yes":
            for student in students:
                if (
                    student["name"].lower() == name.lower()
                    and student["section"].lower() == section.lower()
                ):
                    students.remove(student)
                    print("Student deleted successfully!")
                    return

        elif confirmation == "no":
            print("Deletion cancelled.")
            return

        else:
            print("Please enter yes or no.")


def show_failed_students(students):
    if not students:
        print("No students registered.")
        return

    found_failed_students = False

    for student in students:
        failed_subjects = []

        for subject in ["spanish", "english", "social_studies", "science"]:
            if student[subject] < 60:
                failed_subjects.append(subject)

        if failed_subjects:
            found_failed_students = True

            print(f"Name: {student['name']}")
            print(f"Section: {student['section']}")
            print("Failed subjects:")

            for subject in failed_subjects:
                print(f"{subject}: {student[subject]}")

            print("--------------------------")

    if not found_failed_students:
        print("No failed students.")