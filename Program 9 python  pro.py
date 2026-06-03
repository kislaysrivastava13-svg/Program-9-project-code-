import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

students = []

def register_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    marks = float(input("Enter Marks (0-100): "))

    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    else:
        grade = "D"

    student = {
        "ID": sid,
        "Name": name,
        "Marks": marks,
        "Grade": grade
    }

    students.append(student)
    print("Student Registered Successfully!")

def enroll_course():
    sid = input("Enter Student ID: ")
    course = input("Enter Course Name: ")

    for s in students:
        if s["ID"] == sid:
            s["Course"] = course
            print("Course Enrolled Successfully!")
            return

    print("Student Not Found!")

def display_students():
    if not students:
        print("No Records Found.")
        return

    print("\nStudent Records")
    for s in students:
        print(s)

def search_student():
    sid = input("Enter Student ID to Search: ")

    for s in students:
        if s["ID"] == sid:
            print("Record Found:")
            print(s)
            return

    print("Student Not Found.")

def sort_students():
    sorted_list = sorted(
        students,
        key=lambda x: x["Marks"],
        reverse=True
    )

    print("\nStudents Sorted by Marks")
    for s in sorted_list:
        print(s)
def calculate_fee():
    tuition = float(input("Enter Tuition Fee: "))
    lab = float(input("Enter Lab Fee: "))
    library = float(input("Enter Library Fee: "))

    total = tuition + lab + library

    print("Total Fee =", total)
def save_records():
    with open("data/students.txt", "w") as f:
        for s in students:
            f.write(str(s) + "\n")

    print("Records Saved Successfully.")

def read_records():
    try:
       with open("data/students.txt", "r") as f:
            print("\nStored Records")
            print(f.read())
    except FileNotFoundError:
        print("File Not Found!")
def scan_directory():
    path = input("Enter Directory Path: ")

    try:
        files = os.listdir(path)

        print("\nFiles and Folders")
        for item in files:
            print(item)

    except FileNotFoundError:
        print("Directory Not Found!")

def analytics():

    if not students:
        print("No Data Available.")
        return

    marks = [s["Marks"] for s in students]

    arr = np.array(marks)

    print("\nPerformance Analytics")
    print("Average Marks =", np.mean(arr))
    print("Maximum Marks =", np.max(arr))
    print("Minimum Marks =", np.min(arr))

    df = pd.DataFrame(students)

    print("\nDataFrame View")
    print(df)

    plt.bar(df["Name"], df["Marks"])
    plt.title("Student Performance")
    plt.xlabel("Students")
    plt.ylabel("Marks")
    plt.show()

while True:

    print("\n===== SMART CAMPUS INFORMATION SYSTEM =====")
    print("1. Register Student")
    print("2. Enroll Course")
    print("3. Display Students")
    print("4. Search Student")
    print("5. Sort Students")
    print("6. Calculate Fee")
    print("7. Save Records")
    print("8. Read Records")
    print("9. Scan Directory")
    print("10. Analytics")
    print("11. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        register_student()

    elif choice == 2:
        enroll_course()

    elif choice == 3:
        display_students()

    elif choice == 4:
        search_student()

    elif choice == 5:
        sort_students()

    elif choice == 6:
        calculate_fee()

    elif choice == 7:
        save_records()

    elif choice == 8:
        read_records()

    elif choice == 9:
        scan_directory()

    elif choice == 10:
        analytics()

    elif choice == 11:
        print("Exiting Smart Campus Information System...")
        break

    else:
        print("Invalid Choice!")