import random

# 100 student records
students = []
for i in range(1, 101):
    students.append({
        "id": i,
        "name": f"Student{i}",
        "score": random.randint(0, 100)
    })

# group names
high_performers = []
average_performers = []
low_performers = []

# categories of student
for student in students:
    student_data = {student['id']: (student['name'], student['score'])}
    if student['score'] >= 70:
        high_performers.append(student_data)
    elif 50 <= student['score'] < 70:
        average_performers.append(student_data)
    else:
        low_performers.append(student_data)


print(f"High Performers: {len(high_performers)}")
print(f"Average Performers: {len(average_performers)}")
print(f"Low Performers: {len(low_performers)}\n")

print("All High Performers:", high_performers)
print("\nAll Average Performers:", average_performers)
print("\nAll Low Performers:", low_performers)
