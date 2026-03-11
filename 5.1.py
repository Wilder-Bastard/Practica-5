print("5.1) Соединение n слов ") #
n = int(input("Введите количество слов:\n"))
result = ""
for i in range(n):
    word = input(f"Введите слово {i+1}:\n")
    if i == 0:
        result = word
    else:
        result = result + " " + word
print("Результат:", result)
print("." * 76)

