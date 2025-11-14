""""Given a list of students’ scores, write a Python program that:

1. Prints each student’s name, score, and grade message.
2. Counts and displays how many students fall in each grade category.

input example:

[
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 48},
    {"name": "Chris", "score": 72},
    {"name": "Diana", "score": 90},
    {"name": "Elvis", "score": 60}
]
Output example:

Alice scored 85 → Very Good
Bob scored 48 → Fail
Chris scored 72 → Good
Diana scored 90 → Excellent
Elvis scored 60 → Pass


Grade Summary:
Fail: 1 student(s)
Pass: 1 student(s)
Good: 1 student(s)
Very Good: 1 student(s)
Excellent: 1 student(s)
"""

students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 48},
    {"name": "Chris", "score": 72},
    {"name": "Diana", "score": 90},
    {"name": "Elvis", "score": 60}
]

def grade(score):
    if score < 50:
        return "Fail"
    elif score <= 64:
        return "Pass"
    elif score <= 79:
        return "Good"
    elif score <= 89:
        return "Very Good"
    else:
        return "Excellent"

counts = {
    "Fail": 0,
    "Pass": 0,
    "Good": 0,
    "Very Good": 0,
    "Excellent": 0
}

for student in students:
    name = student["name"]
    score = student["score"]
    student_grade = grade(score)

    print(f"{name} scored {score} → {student_grade}")

    counts[student_grade] += 1

print("Grade Summary:")
print(f"Fail: {counts['Fail']} student(s)")
print(f"Pass: {counts['Pass']} student(s)")
print(f"Good: {counts['Good']} student(s)")
print(f"Very Good: {counts['Very Good']} student(s)")
print(f"Excellent: {counts['Excellent']} student(s)")