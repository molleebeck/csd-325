# Author: Mollee Beck
# Date: November 29, 2026
# Assignment: Module 8 - JSON Practice
# Description: This program loads student information from a JSON file,
# displays the original student list, adds a new student, and saves
# the updated list back to the JSON file.


import json

# Load the student information from the JSON file
with open("student.json", "r") as file:
    student_list = json.load(file)


# Function to print the student list
def print_students():
    for student in student_list:
        print(
            f"{student['L_Name']}, {student['F_Name']} : "
            f"ID = {student['Student_ID']} , "
            f"Email = {student['Email']}"
        )


# Display the original student list
print("Original Student List:")
print_students()

# Add a new student to the list
new_student = {
    "F_Name": "Mollee",
    "L_Name": "Beck",
    "Student_ID": 90001,
    "Email": "mo.beck@fictional.com"
}

student_list.append(new_student)

# Display the updated student list
print("\nUpdated Student List:")
print_students()

# Save the updated student list to the JSON file
with open("student.json", "w") as file:
    json.dump(student_list, file, indent=4)

# Notify the user that the file was updated
print("\nThe student.json file has been updated!")