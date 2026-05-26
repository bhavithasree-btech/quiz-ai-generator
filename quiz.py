import random
import time
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

score = 0

print(Fore.CYAN + "===================================")
print(Fore.CYAN + "       AI QUIZ GENERATOR")
print(Fore.CYAN + "===================================")

# Difficulty Selection
print("\nSelect Difficulty Level")
print("1. Easy")
print("2. Medium")
print("3. Hard")

choice = input("Enter choice (1/2/3): ")

# EASY QUESTIONS
easy_questions = [

    {
        "question": "What is Python?",
        "options": ["A Snake", "Programming Language", "Game", "Browser"],
        "answer": "Programming Language"
    },

    {
        "question": "What is HTML?",
        "options": ["Database", "Markup Language", "Operating System", "Game"],
        "answer": "Markup Language"
    },

    {
        "question": "What is CSS?",
        "options": ["Styling Language", "Database", "Compiler", "Browser"],
        "answer": "Styling Language"
    },

    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*", "<!--"],
        "answer": "#"
    },

    {
        "question": "Which keyword is used for loop in Python?",
        "options": ["repeat", "loop", "for", "iterate"],
        "answer": "for"
    }
]

# MEDIUM QUESTIONS
medium_questions = [

    {
        "question": "What is AI?",
        "options": ["Artificial Intelligence", "Internet", "Compiler", "CPU"],
        "answer": "Artificial Intelligence"
    },

    {
        "question": "What is CSS used for?",
        "options": ["Styling", "Gaming", "Database", "Networking"],
        "answer": "Styling"
    },

    {
        "question": "Which function is used to display output in Python?",
        "options": ["display()", "show()", "print()", "output()"],
        "answer": "print()"
    },

    {
        "question": "Which data type stores True or False?",
        "options": ["int", "float", "bool", "char"],
        "answer": "bool"
    },

    {
        "question": "Which operator is used for equality check?",
        "options": ["=", "==", "!=", "==="],
        "answer": "=="
    }
]

# HARD QUESTIONS
hard_questions = [

    {
        "question": "Which library is used for Machine Learning?",
        "options": ["NumPy", "TensorFlow", "Tkinter", "Pygame"],
        "answer": "TensorFlow"
    },

    {
        "question": "Which method adds item in list?",
        "options": ["insert()", "append()", "add()", "push()"],
        "answer": "append()"
    },

    {
        "question": "Which keyword is used to create function in Python?",
        "options": ["func", "define", "def", "function"],
        "answer": "def"
    },

    {
        "question": "What does OOP stand for?",
        "options": [
            "Object Oriented Programming",
            "Online Output Program",
            "Object Output Process",
            "Open Operating Program"
        ],
        "answer": "Object Oriented Programming"
    },

    {
        "question": "Which keyword is used to stop loop?",
        "options": ["continue", "pass", "break", "stop"],
        "answer": "break"
    }
]

# Select Questions
if choice == "1":
    questions = easy_questions
    level = "Easy"

elif choice == "2":
    questions = medium_questions
    level = "Medium"

elif choice == "3":
    questions = hard_questions
    level = "Hard"

else:
    print(Fore.RED + "Invalid Choice")
    exit()

print(Fore.YELLOW + f"\nYou selected {level} level")

# Random Questions
random.shuffle(questions)

# Quiz Start
for i, q in enumerate(questions):

    print(Fore.BLUE + f"\nQuestion {i+1}")
    print(Fore.WHITE + q["question"])

    # Display Options
    for index, option in enumerate(q["options"], start=1):
        print(f"{index}. {option}")

    # Start Timer
    start_time = time.time()

    try:
        answer_number = int(input("\nEnter option number (1-4): "))

        # Check valid option
        if answer_number < 1 or answer_number > 4:
            print(Fore.RED + "Invalid Option")
            continue

    except ValueError:
        print(Fore.RED + "Please enter numbers only")
        continue

    # End Timer
    end_time = time.time()

    total_time = end_time - start_time

    # Timer Check
    if total_time > 15:
        print(Fore.RED + "Time Over! Question Skipped")
        continue

    # Selected Answer
    selected_answer = q["options"][answer_number - 1]

    # Validate Answer
    if selected_answer.lower() == q["answer"].lower():

        print(Fore.GREEN + "Correct Answer!")
        score += 1

    else:

        print(Fore.RED + "Wrong Answer!")
        print(Fore.YELLOW + f"Correct Answer: {q['answer']}")

# Final Result
print(Fore.CYAN + "\n===================================")
print(Fore.CYAN + "         QUIZ COMPLETED")
print(Fore.CYAN + "===================================")

print(Fore.GREEN + f"Final Score: {score}/{len(questions)}")

# Save Score
with open("scores.txt", "a") as file:
    file.write(f"Difficulty: {level} | Score: {score}/{len(questions)}\n")

print(Fore.MAGENTA + "Score Saved Successfully")