#  QA Automation

Цей проєкт — автоматизований тестовий фреймворк для перевірки веб-додатків та API.
Фреймворк реалізує тестування UI (на прикладі Demoblaze) та API (на прикладі Demoblaze та Restful-Booker, включаючи повні CRUD-ланцюжки).

## 🛠 Технологічний стек
* **Мова програмування:** Python 3.10+
* **Тестовий фреймворк:** Pytest
* **API тестування:** Requests
* **UI тестування:** Playwright / Selenium *(залиште той інструмент, який ви використовували, інше видаліть)*
* **Репортинг:** Allure Report

## ⚙️ Передумови (Prerequisites)
Перед початком переконайтеся, що на вашому комп'ютері встановлено:

1. **[Java](https://www.java.com/) версії 8 або вище.** * *Примітка: Фреймворк написаний на Python, але Java необхідна виключно для роботи генератора Allure-звітів.*
   * *Перевірити наявність можна командою:* `java -version`
2. **[Python](https://www.python.org/downloads/) (версії 3.10 або вище).**
3. **[Allure Commandline](https://docs.qameta.io/allure/#_installing_a_commandline)** (для генерації HTML-звітів).
   * *Windows (через Scoop):* `scoop install allure`
   * *Mac (через Homebrew):* `brew install allure`

## 📥 Встановлення та налаштування локально

1. **Клонуйте репозиторій:**
   ```bash
   git clone https://github.com/YuriyDmuhail/tglabtask.git
   cd <назва_папки_проєкту>
2. **Створіть та активуйте віртуальне середовище:**
   * *Windows:* `python -m venv .venv
                            .venv\Scripts\activate`
   * *macOS/Linux* `python3 -m venv .venv
                      source .venv/bin/activate`
3. **Встановіть залежності:**
   ```bash
   pip install -r requirements.txt
   
## 🏃‍♂️ Запуск тестів

1. **Фреймворк підтримує динамічне перемикання доменів через параметр --env (за замовчуванням використовується prod)
, а також параметр --ui, який запускає 2е2 тести з відображенням .**

   ```bash
   pytest --env=prod
   
## 🏃Генерація Allure звіту
1. **Запустіть тести зі збором результатів**

   ```bash
   pytest --env=prod -q --alluredir=allure-results --clean-alluredir

2. **Згенеруйте HTML-звіт (Single File):**

   ```bash
   allure generate --single-file allure-results -o allure_report --clean
3. **Перегляд звіту:**
Перейдіть у згенеровану папку allure_report та просто відкрийте файл index.html у будь-якому зручному для вас браузері (Chrome, Edge, Firefox)