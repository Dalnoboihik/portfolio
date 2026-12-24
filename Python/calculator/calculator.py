print("Калькулятор")
print("(1)Сложение")
print("(2)Вычитание")
print("(3)Умножение")
print("(4)Деление")

one = int(input("Введите первое число:"))
to = int(input("Введите второе число:"))
znak = int(input("Введите знак:"))

if znak == 1:
    print(one + to)

if znak == 2:
    print(one - to)

if znak == 3:
    print(one * to)

if znak == 4:
    print(one / to)