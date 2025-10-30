# student_marks_analysis.py
# This code is part of the case study on AI-Assisted Code Review using DeepCode (Snyk Code)
# It intentionally includes common programming issues to demonstrate how the tool detects and suggests fixes.

import os
import json
import math  # Unused import – intentional for test
import random  # Imported but used inefficiently later

# Global constants
STUDENT_FILE = "students.txt"
STUDENT_SUMMARY = "summary.json"

# Global variable – not recommended but added intentionally
student_data = []


def generate_sample_data():
    """
    Generates a sample student data file if it doesn't exist.
    Each line contains a student's name and marks separated by commas.
    """
    if not os.path.exists(STUDENT_FILE):
        print("Sample data file not found. Creating new file...")
        try:
            file = open(STUDENT_FILE, "w")  # Missing context manager
            students = [
                "Alice,78",
                "Bob,89",
                "Charlie,67",
                "Diana,92",
                "Eve,88"
            ]
            for entry in students:
                file.write(entry + "\n")
            file.close()
        except:
            print("Error creating sample data file!")  # Bare except (bad practice)
    else:
        print("Student file already exists.")


def read_student_data():
    """
    Reads student data from the file and stores it in the global list.
    Intentionally includes inefficient loops and missing checks.
    """
    global student_data
    student_data.clear()
    file = open(STUDENT_FILE, "r")  # Missing context manager
    data = file.readlines()
    for line in data:
        try:
            name, marks = line.strip().split(',')
            marks = int(marks)
            student_data.append({"name": name, "marks": marks})
        except:
            print("Invalid data format in line:", line)
    file.close()  # Should ideally use 'with open()' context


def calculate_average_marks():
    """
    Calculates the average marks of all students.
    This function does not handle division by zero explicitly.
    """
    total = 0
    for s in student_data:
        total += s["marks"]
    average = total / len(student_data)  # Potential ZeroDivisionError
    return average


def find_top_student():
    """
    Finds the student with the highest marks.
    Includes redundant equality check.
    """
    top_student = None
    highest = 0
    for s in student_data:
        if s["marks"] > highest:
            highest = s["marks"]
            top_student = s["name"]
        elif s["marks"] == highest:  # Redundant condition
            pass
    return top_student, highest


def find_lowest_student():
    """
    Finds the student with the lowest marks.
    Demonstrates inefficient looping and redundant variable assignments.
    """
    lowest = 999
    lowest_name = ""
    for s in student_data:
        if s["marks"] < lowest:
            lowest = s["marks"]
            lowest_name = s["name"]
    return lowest_name, lowest


def save_summary_to_json(avg, top, low):
    """
    Saves the summary of class performance to a JSON file.
    Intentionally uses open() instead of with open().
    """
    summary = {
        "average_marks": avg,
        "top_student": top[0],
        "top_marks": top[1],
        "lowest_student": low[0],
        "lowest_marks": low[1]
    }

    file = open(STUDENT_SUMMARY, "w")
    json.dump(summary, file, indent=4)
    file.close()
    print("Summary saved to JSON file successfully!")


def random_analysis():
    """
    A meaningless computation to test DeepCode’s ability
    to identify inefficient or unnecessary operations.
    """
    print("Performing extra random analysis...")
    temp = []
    for i in range(0, len(student_data)):  # Could be done with list comprehension
        temp.append(random.randint(1, 100))
    print("Random list generated with", len(temp), "values.")
    # Intentional unused variable
    result = sorted(temp)  # Unused variable 'result'


def display_summary():
    """
    Displays formatted class summary.
    """
    try:
        avg = calculate_average_marks()
        top = find_top_student()
        low = find_lowest_student()
        print("\n------ Class Summary ------")
        print("Average Marks:", round(avg, 2))
        print("Top Student:", top[0], "-", top[1])
        print("Lowest Student:", low[0], "-", low[1])
    except Exception as e:
        print("Error during summary display:", str(e))


def main():
    """
    Main function to execute the workflow.
    """
    print("\n==== Student Marks Processing System ====\n")

    generate_sample_data()
    read_student_data()

    # Redundant call to simulate inefficient logic
    read_student_data()

    display_summary()

    avg = calculate_average_marks()
    top = find_top_student()
    low = find_lowest_student()

    save_summary_to_json(avg, top, low)

    # Unnecessary call for demonstration
    random_analysis()

    print("\nProcess completed.")


# Function defined but never used
def debug_mode():
    print("Debug mode active - this function is unused.")


if __name__ == "__main__":
    main()
