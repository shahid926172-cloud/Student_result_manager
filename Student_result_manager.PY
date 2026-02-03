students = []  

# ==================== FUNCTIONS ====================

def add_student():
    name = input("Enter student name: ")
    cls = input("Enter class: ")
    marks = int(input("Enter marks: "))
    students.append([name, cls, marks])
    print("\n Student Added Successfully!\n")


def delete_student():
    name = input("Enter name to delete: ")
    for s in students:
        if s[0].lower() == name.lower():
            students.remove(s)
            print("\n Student Deleted.\n")
            break
    else:
        print("\n Student Not Found.\n")


def search_student():
    keyword = input("Enter name keyword: ").lower()
    result = [s for s in students if keyword in s[0].lower()]
    print("\n Search Result:", result if result else "No match found", "\n")


def update_marks():
    name = input("Enter name to update: ")
    for s in students:
        if s[0].lower() == name.lower():
            new = int(input("Enter new marks: "))
            s[2] = new
            print("\n Marks Updated!\n")
            break
    else:
        print("\n Student Not Found.\n")


def show_all():
    print("\n----- STUDENT LIST -----")
    if not students:
        print("No records found.\n")
        return

    for s in students:
        print(f"Name: {s[0]}  |  Class: {s[1]}  |  Marks: {s[2]}")
    print()


def sort_students():
    print("\n---- SORTED STUDENTS (First Name → Last Name) ----")

    sorted_list = sorted(
        students,
        key=lambda s: (s[0].split()[0].lower(),
                       s[0].split()[-1].lower())
    )

    for s in sorted_list:
        print(f"Name: {s[0]}  |  Class: {s[1]}  |  Marks: {s[2]}")
    print()


def check_student_by_class():
    name = input("Enter student name: ").lower()
    cls = input("Enter class: ").lower()

    if any(name == s[0].lower() and cls == s[1].lower() for s in students):
        print(f"\n{name.title()} exists in class {cls.upper()}.\n")
    else:
        print(f"\n{name.title()} NOT found in class {cls.upper()}.\n")


def slicing_by_class():
    cls = input("Enter class to show slicing: ").strip()
    class_students = [s for s in students if s[1].lower() == cls.lower()]

    if not class_students:
        print("\nNo students found in this class.\n")
        return

    print(f"\nAll students in class {cls}:")
    for s in class_students:
        print(f"Name: {s[0]}  |  Class: {s[1]}  |  Marks: {s[2]}")

    # # ------------ Correct Slicing ------------
    # sliced = class_students[:2]   # First 2 records
    # print("\n--- SLICING (First 2 Students) ---")
    # for s in sliced:
    #     print(f"Name: {s[0]}  |  Class: {s[1]}  |  Marks: {s[2]}")
    print()


# ==================== MAIN MENU ====================

while True:
    print("""
========= Student Result Manager =========
1. Add Student
2. Delete Student
3. Search Student
4. Update Marks
5. Show All Students
6. Sort By Name
7. Check Student Membership
8. Slicing By Class
9. Exit
""")
    ch = input("Enter choice: ")

    if ch == "1": add_student()
    elif ch == "2": delete_student()
    elif ch == "3": search_student()
    elif ch == "4": update_marks()
    elif ch == "5": show_all()
    elif ch == "6": sort_students()
    elif ch == "7": check_student_by_class()
    elif ch == "8": slicing_by_class()
    elif ch == "9":
        print("\n Program Exited. Goodbye!\n")
        break
    else:
        print("\n Invalid Choice! Please Try Again.\n")