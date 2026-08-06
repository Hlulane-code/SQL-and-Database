from student import view_students, add_student, update_student, delete_student, search_student
from database import connection

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. View Students")
    print("2. Add Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        view_students()

    elif choice == "2":
        add_student()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        search_student()

    elif choice == "6":
        connection.close()
        print("Exiting the program.")
        break

    else:
        print("Invalid option.")