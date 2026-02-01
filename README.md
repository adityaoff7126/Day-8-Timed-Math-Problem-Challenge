# Math Speed Game (Python)

A simple terminal-based math speed game built with Python.
Solve randomly generated arithmetic problems as fast and accurately as possible.

---

## Features

- Random arithmetic problems
- Supported operations: +, -, *
- Score tracking
- Wrong attempt counter
- Time tracking
- Same question repeats until answered correctly

---

## How It Works

1. The program generates a random math expression.
2. One problem is shown at a time.
3. You must enter the correct answer to continue.
4. Wrong answers are counted.
5. After all problems are solved, total time is displayed.

---

## Configuration

OPERATOR = ["+", "-", "*"]  
LEFT = 67  
RIGHT = 67  
TOTAL_PROBLEM = 10  

---

## Requirements

- Python 3.x
- Uses only built-in libraries (`random`, `time`)

---

## How to Run

1. Save the file as `math_game.py`
2. Run the program using:

python math_game.py

---

## Sample Output

Welcome Let's Begin  
----------------------------  
Problem #1  
12 * 4: 48  
Problem #2  
23 + 11: 34  
Time you taken 42s  

---

## Full Code

import random  
import time  

OPERATOR = ["+", "-", "*"]  
LEFT = 67  
RIGHT = 67  
TOTAL_PROBLEM = 10  

score = 0  
wrong = 0  

def generate_problem():  
    left = random.randint(0, LEFT)  
    right = random.randint(0, RIGHT)  
    oper = random.choice(OPERATOR)  
    expr = str(left) + " " + oper + " " + str(right)  
    ans = eval(expr)  
    return ans, expr  

start = time.time()  

print("Welcome Let's Begin")  
print("----------------------------")  
time.sleep(1)  

for i in range(TOTAL_PROBLEM):  
    ans, expr = generate_problem()  
    while True:  
        user = input("Problem #" + str(i + 1) + "\n" + expr + ": ")  
        if user == str(ans):  
            score += 1  
            break  
        wrong += 1  

end = time.time()  
ti = round(end - start)  

print("Your Score:", score, "/", TOTAL_PROBLEM)  
print("Wrong Attempts:", wrong)  
print("Time you taken", ti, "s")  

---

## Concepts Used

- Functions
- Loops
- Conditionals
- Random module
- Time measurement

---

## Possible Improvements

- Add division with validation
- Difficulty levels
- Accuracy percentage
- Countdown timer
- Save best time to a file

---

## Author

Beginner Python practice project
