import random 

simvol = '+-/*!&$#?=@<>abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'
kol = input('Количество паролей:'+ "\n")
dlina = input('Длина пароля:'+ "\n")
kol = int(kol)
dlina = int(dlina)

for n in range(kol):
    password =''
    for i in range(dlina):
        password += random.choice(simvol)
        print(password)