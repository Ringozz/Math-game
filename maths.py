import random
import os

# ANSI color codes
class Colors:
    HEADER = '\033[95m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    CYAN = '\033[96m'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_block(text, width=40, color=Colors.CYAN):
    print(color + "+" + "-" * (width - 2) + "+" + Colors.ENDC)
    lines = text.split('\n')
    for line in lines:
        print(color + "| " + line.ljust(width - 4) + " |" + Colors.ENDC)
    print(color + "+" + "-" * (width - 2) + "+" + Colors.ENDC)

def play_math_game():
    score = 0
    clear_screen()
    print_block("Welcome to the Math Game!", 40, Colors.HEADER)
    for i in range(5):  # 5 questions
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)
        operation = random.choice(['+', '-'])
        if operation == '+':
            correct = num1 + num2
        else:
            correct = num1 - num2
        question = f"Question {i+1}: What is {num1} {operation} {num2}?"
        print_block(question, 40, Colors.CYAN)
        answer = input("Your answer: ")
        try:
            if int(answer) == correct:
                print_block("Correct!", 40, Colors.OKGREEN)
                score += 1
            else:
                print_block(f"Wrong! The correct answer is {correct}.", 40, Colors.FAIL)
        except ValueError:
            print_block("Please enter a valid number.", 40, Colors.WARNING)
    print_block(f"Game over! Your score is {score}/5.", 40, Colors.HEADER)

if __name__ == "__main__":
    play_math_game()