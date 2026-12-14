from menu import show_menu
from actions import register_student, show_students, show_student_average, show_top_three, calculate_general_average, delete_student, show_failed_students
from data import export_to_csv, import_from_csv

students = []


def main():
    while True:
        option = show_menu()

        if option == "1":
            register_student(students)

        elif option == "2":
            show_students(students)

        elif option == "3":
            show_student_average(students)

        elif option == "4":
            show_top_three(students)

        elif option == "5":
            calculate_general_average(students)

        elif option == "6":
            import_from_csv(students)    

        elif option == "7":
            delete_student(students)   

        elif option == "8":
            show_failed_students(students)     

        elif option == "9":
            export_to_csv(students)


        elif option == "10":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()