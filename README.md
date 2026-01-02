# AnorBank API Automation Project

---

## Language Versions / Выбор языка
- [English Version](#english-version)
- [Русская версия](#russian-version)

---

<a name="english-version"></a>
## English Version

### Overview
Automated API tests for ReqRes.in. 
Key feature: Implemented a Mocking system to bypass Cloudflare 403 errors, ensuring stable and fast test execution.

### Tech Stack
- Language: Python 3.13
- Framework: Pytest
- Architecture: Modular (Core/Tests/Data)

### Installation
1. Clone: `git clone https://github.com/dilshat7/AnorBank_Project.git`
2. Environment: `python -m venv .venv`
3. Install: `pip install -r requirements.txt`
4. Run: `pytest -v -s`

---

<a name="russian-version"></a>
## Русская версия

### Обзор проекта
Автотесты для API ReqRes.in. 
Особенность: Реализована система Mock-заглушек для обхода ошибок 403 (Cloudflare), что гарантирует стабильность тестов.

### Стек технологий
- Язык: Python 3.13
- Фреймворк: Pytest
- Архитектура: Модульная (Core/Tests/Data)

### Запуск
1. Клонировать: `git clone https://github.com/dilshat7/AnorBank_Project.git`
2. Окружение: `python -m venv .venv`
3. Установить: `pip install -r requirements.txt`
4. Запуск: `pytest -v -s`
