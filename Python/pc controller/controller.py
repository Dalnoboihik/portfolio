import webbrowser
import datetime
import subprocess

from datetime import datetime
curent_datetime = datetime.now()
print("Командная строка")
print(curent_datetime.strftime("Запущено: [%Y.%m.%d %H:%M:%S]"))


while True:
    command = input("> ").strip().lower()
    if command == "сайт":
        webbrowser.open("https://brewski-code.ru")

    elif command == "блок":
        subprocess.run(["rundll32.exe", "user32.dll", "LockWorkStation"])

    elif command == "время":
        now = datetime.datetime.now()
        print("Сейчас:",
            now.strftime("%H:%M:%S"))

    elif command == "выход":
        print("Отключаюсь")
        break

    else:
        print("Такой команды нет!")
