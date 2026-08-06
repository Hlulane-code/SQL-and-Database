from database import connection


def view_students():
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    print("\n===== STUDENTS =====")

    for student in students:
        print(student)

    cursor.close()


def add_student():
    cursor = connection.cursor()

    first_name = input("First Name: ")
    last_name = input("Last Name: ")
    gender = input("Gender: ")
    date_of_birth = input("Date of Birth (YYYY-MM-DD): ")
    email = input("Email: ")
    phone = input("Phone: ")
    address = input("Address: ")

    sql = """
    INSERT INTO students
    (first_name, last_name, gender, date_of_birth, email, phone, address)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        first_name,
        last_name,
        gender,
        date_of_birth,
        email,
        phone,
        address
    )

    cursor.execute(sql, values)
    connection.commit()

    print("\nStudent added successfully!")

    cursor.close()

def update_student():
    cursor = connection.cursor()

    student_id = input("\nEnter Student ID to update: ")

    cursor.execute(
        "SELECT * FROM students WHERE student_id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    if student is None:
        print("Student not found.")
        cursor.close()
        return

    print("\nCurrent Student Details")
    print(student)

    first_name = input("New First Name: ")
    last_name = input("New Last Name: ")
    gender = input("New Gender: ")
    date_of_birth = input("New Date of Birth (YYYY-MM-DD): ")
    email = input("New Email: ")
    phone = input("New Phone: ")
    address = input("New Address: ")

    sql = """
    UPDATE students
    SET first_name=%s,
        last_name=%s,
        gender=%s,
        date_of_birth=%s,
        email=%s,
        phone=%s,
        address=%s
    WHERE student_id=%s
    """

    values = (
        first_name,
        last_name,
        gender,
        date_of_birth,
        email,
        phone,
        address,
        student_id
    )

    cursor.execute(sql, values)
    connection.commit()

    print("\nStudent updated successfully!")

    cursor.close()

def delete_student():
    cursor = connection.cursor()

    student_id = input("\nEnter Student ID to delete: ")

    cursor.execute(
        "SELECT * FROM students WHERE student_id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    if student is None:
        print("Student not found.")
        cursor.close()
        return

    print("\nStudent Found:")
    print(student)

    confirm = input("\nAre you sure you want to delete this student? (Y/N): ")

    if confirm.upper() == "Y":
        cursor.execute(
            "DELETE FROM students WHERE student_id = %s",
            (student_id,)
        )

        connection.commit()

        print("\nStudent deleted successfully!")

    else:
        print("\nDeletion cancelled.")

    cursor.close()

    
def search_student():
    cursor = connection.cursor()

    print("\n===== SEARCH STUDENT =====")
    print("1. Search by Student ID")
    print("2. Search by First Name")
    print("3. Search by Last Name")

    option = input("Choose an option: ")

    if option == "1":
        student_id = input("Enter Student ID: ")

        cursor.execute(
            "SELECT * FROM students WHERE student_id = %s",
            (student_id,)
        )

    elif option == "2":
        first_name = input("Enter First Name: ")

        cursor.execute(
            "SELECT * FROM students WHERE first_name LIKE %s",
            ("%" + first_name + "%",)
        )

    elif option == "3":
        last_name = input("Enter Last Name: ")

        cursor.execute(
            "SELECT * FROM students WHERE last_name LIKE %s",
            ("%" + last_name + "%",)
        )

    else:
        print("Invalid option.")
        cursor.close()
        return

    students = cursor.fetchall()

    if len(students) == 0:
        print("\nNo students found.")

    else:
        print("\n===== RESULTS =====")

        for student in students:
            print(student)

    cursor.close()