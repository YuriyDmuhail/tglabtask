## ⚙️ Частина 4: Побудова процесу тестування (CI/CD)

### 🔄 Тригери запуску (Triggers)
Пайплайн налаштований на автоматичний запуск у таких випадках:
* При кожному **Push** у головну гілку (`main` або `master`).
* При створенні **Pull Request** у головну гілку.

### 📝 GitHub Actions Pipeline (`.github/workflows/tests.yml`)

Для реалізації CI/CD створено файл конфігурації `.github/workflows/tests.yml`. Ось його базовий вміст:

```yaml
name: Automated Tests

on:
  push:
    branches: [ "main", "master" ]
  pull_request:
    branches: [ "main", "master" ]
  workflow_dispatch:
    inputs:
      env:
        description: 'Оберіть середовище для запуску (Environment)'
        required: true
        default: 'prod'
        type: choice
        options:
          - prod
          - preprod
          - dev1
          - dev2

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - name: 📥 Checkout repository
        uses: actions/checkout@v4

      - name: 🐍 Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.10"

      - name: 📦 Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt

      - name: 🧪 Run tests (API & UI)
        # Якщо хоч один тест впаде, цей крок отримає статус FAILED
        run: pytest --env=${{ inputs.env || 'prod' }} --alluredir=allure-results

      - name: 📊 Install Allure Commandline
        if: always()
        run: npm install -g allure-commandline

      - name: 📄 Generate Allure Single-File Report
        if: always()
        run: allure generate --single-file allure-results -o allure_report --clean

      - name: 💾 Upload Allure Report Artifact
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: allure-report
          path: allure_report/index.html
          retention-days: 7