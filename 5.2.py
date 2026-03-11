print("(5.2) Соединение неизвестного количества слов до stop") #
result = ""
word = input("Введите слово:\n")
if word != "stop":
    result = word
while word != "stop":
    word = input("Введите следующее слово:\n")
    if word != "stop":
        result = result + " "+ word
print("Результат:", result)
print("." * 76)