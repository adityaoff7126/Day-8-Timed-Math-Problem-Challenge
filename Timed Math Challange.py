import random
import time
OPERATOR = ["+","-","*"]
LEFT = 67
RIGHT = 67
TOTAL_PROBLEM = 10
score = 0
wrong = 0
def generate_problem():
    left = random.randint(0,LEFT)
    right = random.randint(0,RIGHT)
    oper = random.choice(OPERATOR)
    expr = str(left) + " " + oper + " " + str(right)
    ans = eval(expr)
    return ans,expr

# ans, expr = generate_problem()
start = time.time()
print("Welcome Let's Begin")
print("----------------------------")
time.sleep(1)
for i in range(TOTAL_PROBLEM):
    ans, expr = generate_problem()
    while True:
        user = input("Problem #"+ str(i+1) + "\n" + expr + ": ")
        if user == str(ans):
            score += 1
            break
        wrong += 1
end = time.time()
ti = round(end - start)
# print(f"Your Score {score} out of 10 ")
print(f"Time you taken {ti}s")