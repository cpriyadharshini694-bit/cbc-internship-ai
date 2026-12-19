# day-01/hello.py  - run from the repo folder:  python day-01/hello.py
import platform
from datetime import date

name = "Priyadharshini"          
goal = "build an AI chatbot for my daily work"   

print(f"Hi, I am {name}. Today is {date.today():%d %b %Y}.")
print(f"My goal for this internship: {goal}.")
print("Python version:", platform.python_version())
