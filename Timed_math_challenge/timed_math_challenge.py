import random
import time

OPERATORS = ["+", "-", "*"]
MIN_OPERAND = 3
MAX_OPERAND = 12
TOTAL_PROBLEMS = 10

def generate():
    left = random.randint(MIN_OPERAND, MAX_OPERAND)
    right = random.randint(MIN_OPERAND, MAX_OPERAND)
    operator = random.choice(OPERATORS)

    expr = str(left) + " " + operator + " " + str(right)
    ans = eval(expr) 

    return expr, ans

score = 0

input("Press enter to start the test: ")
print("--------------------------------------------------------")

start_time = time.time()

for i in range(TOTAL_PROBLEMS):
    expr, ans = generate()
    first_attempt = True
    while True:
        user_answer = input("Problem No." + str(i + 1) + " : " +  expr + " = ").strip()

        if user_answer == str(ans):
            if first_attempt:
                score += 1
            break
        
        print("Wrong answer try again: ")
        first_attempt = False


end_time = time.time()
total_time = round(end_time - start_time, 2)

print("--------------------------------------------------------")
print("Nice work you finished the test in", total_time, "second")

accuracy = round((score / TOTAL_PROBLEMS) * 100, 2)

print("Your accuracy is :", accuracy)