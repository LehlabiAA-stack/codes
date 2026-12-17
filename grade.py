def calculate_grade(scores):
	if not scores:
		raise ValueError("Enter at least one score.")
	if any(score < 0 or score > 100 for score in scores):
		raise ValueError("Scores must be between 0 and 100.")

	average = sum(scores) / len(scores)
	if average >= 90:
		letter = "A"
	elif average >= 80:
		letter = "B"
	elif average >= 70:
		letter = "C"
	elif average >= 60:
		letter = "D"
	else:
		letter = "F"

	return average, letter


try:
	scores = [float(value) for value in input("Enter scores separated by commas: ").split(",")]
	average, letter = calculate_grade(scores)
	print(f"Average: {average:.2f}%")
	print(f"Grade: {letter}")
except ValueError as error:
	print(f"Invalid input: {error}")
