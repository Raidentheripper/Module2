import os

value = os.environ.get("STUDENT_NAME")

if value:
    print(f"Змінна STUDENT_NAME = {value}")
else:
    print("Змінна STUDENT_NAME відсутня в системі.")