import random
random.randint(1,100)
errors = 0
correct = 0
while errors <3:
    a=random.randint(1,100)
    b = random.randint(1,100)
    print (f"{a}+{b}=", end="")
    user_answer = int(input())
    if user_answer == a+b :
        print ("Правильно, продолжайте")
        correct = correct +1
    else:
        print("You are WRONG")
        errors = errors +1
print (f"Игра окончена, правильных ответов:{correct}")
