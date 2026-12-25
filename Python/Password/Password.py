import random
import string

print("Генератор случайных паролей")


function1 = random.choice(string.ascii_uppercase)
function2 = random.randint(1, 500)
function3 = random.choice(string.ascii_uppercase)
function4 = random.choice(string.ascii_uppercase)
function5 = random.choice(string.ascii_uppercase)
function6 = random.choice(string.ascii_uppercase)
function7 = random.choice(string.ascii_uppercase)
function8 = random.randint(1, 500)
function9 = random.choice(string.ascii_uppercase)
function10 = random.choice(string.ascii_uppercase)
function11 = random.randint(1, 500)

print(f"Ваш пароль: {function1}{function2}{function3}{function4}{function5}{function6}{function7}{function8}{function9}{function10}{function11}")