"""Starter/academic CLI quiz platform. Run: python main.py"""

QUESTIONS = [
    ("What is 2 + 2?", ["3", "4", "5"], 1),
    ("Which language is this written in?", ["Java", "Python", "C"], 1),
    ("What does CPU stand for?", ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility"], 0),
]


def run_quiz():
    score = 0
    for question, options, answer in QUESTIONS:
        print("\n" + question)
        for i, option in enumerate(options, 1):
            print(f"{i}. {option}")
        choice = input("Your answer (number): ").strip()
        if choice.isdigit() and int(choice) - 1 == answer:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. Correct answer: {options[answer]}")
    print(f"\nFinal score: {score}/{len(QUESTIONS)}")


if __name__ == "__main__":
    run_quiz()
