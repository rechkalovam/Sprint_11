
# 🧪 Автоматизированные API-тесты для Доска

Проект для проверки API сайта [https://qa-desk.stand.praktikum-services.ru](https://qa-desk.stand.praktikum-services.ru) с использованием библиотеки Requests и Allure.

## 📌 Стек технологий

- Python 3.9+
- Requests
- [Pytest](https://docs.pytest.org/)
- [Allure Reports](https://docs.qameta.io/allure/)

---
## 🚀 Запуск тестов

### По умолчанию:

```bash
pytest -v --alluredir=allure_results
```
---

## 📊 Генерация Allure-отчета

### Генерация и открытие отчета:

```bash
allure serve allure_results
```

### Только генерация:

```bash
allure generate allure_results --clean -o allure-report
```

### Открытие ранее сгенерированного отчета:

```bash
allure open allure-report
```

---

## 🧪 Структура проекта

```bash
.
├── methods/               # Методы
├── tests/                 # Тесты
├── payloads/              # Тела запросов/ответов
├── helpers.py             # Вспомогательные функции
├── requirements.txt       # Зависимости
├── data.py                # Вспомогательные данные
├── conftest.py            # Фикстуры
├── urls.py                # Урлы
├── images/                # Изображения
└── README.md              # Документация
```