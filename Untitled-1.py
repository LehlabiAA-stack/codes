def calculate_grade():
    """Calculate a student's weighted grade and letter grade."""

    assignments = float(input("Assignments grade (0-100): "))
    midterm = float(input("Midterm grade (0-100): "))
    final_exam = float(input("Final exam grade (0-100): "))

    grades = [assignments, midterm, final_exam]
    if any(grade < 0 or grade > 100 for grade in grades):
        print("Error: grades must be between 0 and 100.")
        return

    final_grade = assignments * 0.40 + midterm * 0.30 + final_exam * 0.30

    if final_grade >= 90:
        letter = "A"
    elif final_grade >= 80:
        letter = "B"
    elif final_grade >= 70:
        letter = "C"
    elif final_grade >= 60:
        letter = "D"
    else:
        letter = "F"

    print(f"Final grade: {final_grade:.2f}% ({letter})")


if __name__ == "__main__":
    calculate_grade()
