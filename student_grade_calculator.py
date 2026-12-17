# ADVANCED STUDENT MANAGEMENT - Student Grade Calculator
# Beginner-friendly Python project
# Run this file in VS Code using: python student_grade_calculator.py

import csv

SUBJECTS = ("Python", "Mathematics", "English", "Physics", "Data Analytics")
PASS_MARK = 40
ATTENDANCE_LIMIT = 75
students = {}  # Dictionary: roll number -> student details


def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Try again.")


def get_roll_number(prompt="Enter roll number: "):
    while True:
        roll = get_non_empty(prompt)
        if not roll.isdigit():
            print("Roll number must contain digits only.")
            continue
        return roll


def get_name():
    while True:
        name = get_non_empty("Enter student name: ")
        if not any(ch.isalpha() for ch in name):
            print("Name cannot contain only numbers.")
        else:
            return name


def get_number(prompt, minimum=0, maximum=100):
    while True:
        try:
            value = float(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Enter a value between {minimum} and {maximum}.")
        except ValueError:
            print("Please enter a valid number.")


def calculate_result(student):
    marks = student["marks"]
    total = sum(marks)
    average = total / len(SUBJECTS)

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    status = "PASS" if all(mark >= PASS_MARK for mark in marks) else "FAIL"
    return total, average, grade, status


def add_student():
    print("\n--- ADD STUDENT ---")
    roll = get_roll_number()
    if roll in students:
        print("This roll number already exists.")
        return

    name = get_name()
    marks = []
    for subject in SUBJECTS:
        marks.append(get_number(f"Enter {subject} marks (0-100): "))

    attendance = get_number("Enter attendance percentage (0-100): ")
    students[roll] = {
        "name": name,
        "marks": marks,
        "attendance": attendance
    }
    print("Student added successfully!")


def display_student_result(roll=None):
    if roll is None:
        roll = get_roll_number("Enter roll number to search: ")

    student = students.get(roll)
    if student is None:
        print("Student not found.")
        return

    total, average, grade, status = calculate_result(student)
    print("\n========== STUDENT RESULT ==========")
    print(f"Roll Number : {roll}")
    print(f"Name        : {student['name']}")
    print("\nSubject-wise Marks:")
    for subject, mark in zip(SUBJECTS, student["marks"]):
        print(f"{subject:<18}: {mark:g}")
    print("------------------------------------")
    print(f"Total Marks : {total:g} / 500")
    print(f"Average     : {average:.2f}")
    print(f"Highest     : {max(student['marks']):g}")
    print(f"Lowest      : {min(student['marks']):g}")
    print(f"Grade       : {grade}")
    print(f"Academic Result : {status}")
    print(f"Attendance  : {student['attendance']:g}%")
    eligibility = "ELIGIBLE" if student["attendance"] >= ATTENDANCE_LIMIT else "NOT ELIGIBLE"
    print(f"Exam Eligibility: {eligibility}")
    if eligibility == "NOT ELIGIBLE":
        print("Reason: Attendance below 75%.")
    print("====================================")


def display_all_students():
    if not students:
        print("No student records available.")
        return

    print("\n---------------- ALL STUDENTS ----------------")
    print(f"{'Roll':<10}{'Name':<20}{'Average':<12}{'Grade':<8}{'Result':<8}")
    for roll, student in students.items():
        _, average, grade, status = calculate_result(student)
        print(f"{roll:<10}{student['name']:<20}{average:<12.2f}{grade:<8}{status:<8}")
    print("------------------------------------------------")


def class_performance_analysis():
    if not students:
        print("No student records available.")
        return

    results = []
    passed = 0
    failed = 0
    for roll, student in students.items():
        total, average, grade, status = calculate_result(student)
        results.append((roll, student["name"], average, grade, status))
        if status == "PASS":
            passed += 1
        else:
            failed += 1

    class_average = sum(item[2] for item in results) / len(results)
    highest = max(results, key=lambda item: item[2])
    lowest = min(results, key=lambda item: item[2])
    pass_percentage = (passed / len(results)) * 100

    print("\n======= CLASS PERFORMANCE ANALYSIS =======")
    print("Total students       :", len(students))
    print(f"Overall class average: {class_average:.2f}")
    print(f"Highest average      : {highest[2]:.2f} ({highest[1]})")
    print(f"Lowest average       : {lowest[2]:.2f} ({lowest[1]})")
    print("Passed students      :", passed)
    print("Failed students      :", failed)
    print(f"Class pass percentage: {pass_percentage:.2f}%")
    print("==========================================")


def find_class_topper():
    if not students:
        print("No student records available.")
        return
    roll, student = max(
        students.items(),
        key=lambda item: calculate_result(item[1])[1]
    )
    _, average, grade, status = calculate_result(student)
    print("\n========== CLASS TOPPER ==========")
    print("Name   :", student["name"])
    print("Roll No:", roll)
    print(f"Average: {average:.2f}")
    print("Grade  :", grade)
    print("Result :", status)
    print("==================================")


def delete_student():
    roll = get_roll_number("Enter roll number to delete: ")
    if roll in students:
        del students[roll]
        print("Student record deleted successfully.")
    else:
        print("Student not found.")


def update_student_marks():
    roll = get_roll_number("Enter roll number: ")
    student = students.get(roll)
    if student is None:
        print("Student not found.")
        return

    print("Select subject:")
    for index, subject in enumerate(SUBJECTS, start=1):
        print(f"{index}. {subject}")
    choice = get_number("Enter subject number (1-5): ", 1, 5)
    index = int(choice) - 1
    student["marks"][index] = get_number(
        f"Enter new {SUBJECTS[index]} marks: "
    )
    print("Marks updated successfully.")
    display_student_result(roll)


def student_ranking():
    if not students:
        print("No student records available.")
        return

    ordered = sorted(
        students.items(),
        key=lambda item: calculate_result(item[1])[1],
        reverse=True
    )
    print("\n========== STUDENT RANKING ==========")
    print(f"{'Rank':<7}{'Roll No':<10}{'Name':<20}{'Average':<10}{'Grade':<7}")
    previous_average = None
    rank = 0
    for position, (roll, student) in enumerate(ordered, start=1):
        _, average, grade, _ = calculate_result(student)
        if previous_average is None or average != previous_average:
            rank = position  # Competition ranking: 1, 1, 3
        print(f"{rank:<7}{roll:<10}{student['name']:<20}{average:<10.2f}{grade:<7}")
        previous_average = average
    print("======================================")


def subject_wise_analysis():
    if not students:
        print("No student records available.")
        return

    print("\n========== SUBJECT-WISE ANALYSIS ==========")
    for index, subject in enumerate(SUBJECTS):
        subject_marks = [
            (roll, student["name"], student["marks"][index])
            for roll, student in students.items()
        ]
        average = sum(item[2] for item in subject_marks) / len(subject_marks)
        highest = max(subject_marks, key=lambda item: item[2])
        lowest = min(subject_marks, key=lambda item: item[2])
        passed = sum(1 for item in subject_marks if item[2] >= PASS_MARK)
        failed = len(subject_marks) - passed
        print(f"\nSubject: {subject}")
        print(f"Class Average  : {average:.2f}")
        print(f"Highest Marks  : {highest[2]:g}")
        print(f"Lowest Marks   : {lowest[2]:g}")
        print(f"Topper         : {highest[1]}")
        print(f"Students Passed: {passed}")
        print(f"Students Failed: {failed}")
        print("-------------------------------------------")


def scholarship_eligibility():
    eligible = []
    for roll, student in students.items():
        _, average, _, status = calculate_result(student)
        if (average >= 85 and student["marks"][0] >= 80
                and student["marks"][1] >= 80 and status == "PASS"):
            eligible.append((roll, student["name"], average))

    print("\n======= SCHOLARSHIP ELIGIBILITY =======")
    if not eligible:
        print("No students are eligible for the scholarship.")
    else:
        for roll, name, average in eligible:
            print(f"\nRoll No : {roll}")
            print(f"Name    : {name}")
            print(f"Average : {average:.2f}")
            print("Status  : Eligible")
    print("\nTotal Eligible Students:", len(eligible))
    print("=======================================")


def re_examination_management():
    failed_students = []
    for roll, student in students.items():
        failed_subjects = [
            (index, subject, student["marks"][index])
            for index, subject in enumerate(SUBJECTS)
            if student["marks"][index] < PASS_MARK
        ]
        if failed_subjects:
            failed_students.append((roll, student, failed_subjects))

    print("\n======= RE-EXAMINATION LIST =======")
    if not failed_students:
        print("No students have failed any subject.")
        return

    for roll, student, failed_subjects in failed_students:
        print(f"\nRoll No: {roll} | Name: {student['name']}")
        for _, subject, mark in failed_subjects:
            print(f"Failed Subject: {subject} | Previous Marks: {mark:g}")

    roll = get_roll_number("\nEnter roll number to update re-exam marks (0 to cancel): ")
    if roll == "0":
        print("Re-examination cancelled.")
        return
    student = students.get(roll)
    if student is None:
        print("Student not found.")
        return

    failed_indexes = [
        index for index, mark in enumerate(student["marks"])
        if mark < PASS_MARK
    ]
    if not failed_indexes:
        print("This student has no failed subjects.")
        return

    for index in failed_indexes:
        subject = SUBJECTS[index]
        student["marks"][index] = get_number(
            f"Enter new {subject} marks: "
        )
    print("\nMarks updated successfully!")
    display_student_result(roll)


def compare_two_students():
    roll1 = get_roll_number("Enter first student's roll number: ")
    roll2 = get_roll_number("Enter second student's roll number: ")
    if roll1 not in students or roll2 not in students:
        print("One or both roll numbers were not found.")
        return
    if roll1 == roll2:
        print("Please enter two different roll numbers.")
        return

    first = students[roll1]
    second = students[roll2]
    print("\n========== STUDENT COMPARISON ==========")
    print(f"Student 1: {first['name']}")
    print(f"Student 2: {second['name']}")
    print(f"\n{'Subject':<20}{first['name']:<12}{second['name']:<12}Better Performer")
    for subject, mark1, mark2 in zip(SUBJECTS, first["marks"], second["marks"]):
        if mark1 > mark2:
            better = first["name"]
        elif mark2 > mark1:
            better = second["name"]
        else:
            better = "Tie"
        print(f"{subject:<20}{mark1:<12g}{mark2:<12g}{better}")

    _, average1, _, _ = calculate_result(first)
    _, average2, _, _ = calculate_result(second)
    print("\n" + first["name"] + f" Average: {average1:.2f}")
    print(second["name"] + f" Average: {average2:.2f}")
    if average1 > average2:
        print("Overall better performer:", first["name"])
    elif average2 > average1:
        print("Overall better performer:", second["name"])
    else:
        print("Overall Result: Both students have equal averages.")
    print("========================================")


def attendance_management():
    if not students:
        print("No student records available.")
        return
    print("\n======= ATTENDANCE MANAGEMENT =======")
    print(f"{'Roll No':<10}{'Name':<20}{'Attendance':<15}{'Eligibility'}")
    for roll, student in students.items():
        status = "Eligible" if student["attendance"] >= ATTENDANCE_LIMIT else "Not Eligible"
        print(f"{roll:<10}{student['name']:<20}{student['attendance']:<15g}{status}")
    print("\nStudents below 75% attendance:")
    low_attendance = [
        (roll, student) for roll, student in students.items()
        if student["attendance"] < ATTENDANCE_LIMIT
    ]
    if not low_attendance:
        print("None")
    else:
        for roll, student in low_attendance:
            print(f"{roll} - {student['name']} ({student['attendance']:g}%)")
    print("======================================")


def export_results_to_csv():
    if not students:
        print("No student records to export.")
        return

    headers = [
        "Roll Number", "Student Name", "Python Marks", "Mathematics Marks",
        "English Marks", "Physics Marks", "Data Analytics Marks",
        "Total Marks", "Average", "Grade", "Result", "Attendance"
    ]
    try:
        with open("student_results.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            for roll, student in students.items():
                total, average, grade, status = calculate_result(student)
                writer.writerow([
                    roll, student["name"], *student["marks"],
                    total, round(average, 2), grade, status,
                    student["attendance"]
                ])
        print("Results exported successfully to student_results.csv")
        print("Find the CSV file in your project folder.")
    except OSError as error:
        print("Could not create CSV file:", error)


def show_menu():
    print("\n=========================================")
    print("       ADVANCED STUDENT MANAGEMENT")
    print("=========================================")
    print("1.  Add Student")
    print("2.  Display Student Result")
    print("3.  Display All Students")
    print("4.  Class Performance Analysis")
    print("5.  Find Class Topper")
    print("6.  Delete Student")
    print("7.  Update Student Marks")
    print("8.  Student Ranking")
    print("9.  Subject-Wise Analysis")
    print("10. Scholarship Eligibility")
    print("11. Re-Examination Management")
    print("12. Compare Two Students")
    print("13. Attendance Management")
    print("14. Export Results to CSV")
    print("15. Exit")
    print("=========================================")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-15): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            display_student_result()
        elif choice == "3":
            display_all_students()
        elif choice == "4":
            class_performance_analysis()
        elif choice == "5":
            find_class_topper()
        elif choice == "6":
            delete_student()
        elif choice == "7":
            update_student_marks()
        elif choice == "8":
            student_ranking()
        elif choice == "9":
            subject_wise_analysis()
        elif choice == "10":
            scholarship_eligibility()
        elif choice == "11":
            re_examination_management()
        elif choice == "12":
            compare_two_students()
        elif choice == "13":
            attendance_management()
        elif choice == "14":
            export_results_to_csv()
        elif choice == "15":
            print("Thank you for using Student Grade Calculator. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 15.")


if __name__ == "__main__":
    main()