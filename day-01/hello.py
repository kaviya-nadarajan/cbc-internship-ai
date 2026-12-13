# day-01/hello.py

import platform
from datetime import date

name = "Kaviya"
goal = "Learn AI and Machine Learning to build real-world applications"

print(f"Hi, I am {name}. Today is {date.today():%d %b %Y}.")
print(f"My goal for this internship: {goal}.")
print("Python version:", platform.python_version())
