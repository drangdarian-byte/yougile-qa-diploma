# Дипломный проект QA: тестирование YouGile

Дипломный проект по ручному и автоматизированному тестированию веб-приложения YouGile в рамках обучения Skypro.

## Объект и область тестирования

YouGile — система управления проектами, досками, колонками и задачами.

Основные направления проверки:
- авторизация пользователя;
- получение и открытие проектов;
- работа с досками и колонками;
- просмотр и создание задач;
- создание и изменение задач через REST API;
- негативные сценарии API.

## Ручное тестирование

Тестовая документация и результаты ручных проверок ведутся в TestIT.

Состав документации:
- 10 функциональных тест-кейсов;
- 7 API-тест-кейсов;
- 10 пунктов нефункционального чек-листа.

Postman используется для выполнения и проверки API-запросов.

## Технологии

- Python 3.12
- Pytest
- Selenium WebDriver
- Requests
- Allure Framework
- Python-dotenv
- Postman
- TestIT

## Автоматизированные тесты

В проекте реализовано 11 автотестов: 6 API и 5 UI.

### API-тесты (6)

1. Получение списка колонок доски.
2. Получение проекта по ID.
3. Создание задачи.
4. Изменение задачи.
5. Получение несуществующей задачи (негативный сценарий).
6. Получение проектов без авторизации (негативный сценарий).

### UI-тесты (5)

1. Успешная авторизация.
2. Открытие существующего проекта.
3. Открытие доски и проверка колонки.
4. Создание задачи через UI.
5. Открытие существующей задачи.

UI-тесты реализованы с использованием паттерна Page Object.

Для синхронизации с интерфейсом используются явные ожидания Selenium WebDriver.

Тесты создания задач предусматривают очистку тестовых данных через YouGile API.

## Структура проекта

```text
yougile-qa-diploma/
├── pages/
│   ├── login_page.py
│   ├── boards_page.py
│   ├── projects_page.py
│   └── tasks_page.py
├── tests/
│   ├── api/
│   │   ├── test_columns.py
│   │   ├── test_projects.py
│   │   ├── test_task_create.py
│   │   ├── test_task_update.py
│   │   └── test_tasks_negative.py
│   └── ui/
│       ├── test_boards.py
│       ├── test_login.py
│       ├── test_projects.py
│       ├── test_task_create.py
│       └── test_tasks.py
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .env.example
├── Skypro_YouGile_Test_Documentation_API_Complete.xlsx
├── .gitignore
├── README.md
└── *.postman_collection.json
```

## Подготовка окружения

Требуется установленный Python 3.12, Google Chrome и доступ к YouGile.

Создание виртуального окружения:

```powershell
python -m venv .venv
```

Активация в PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Установка зависимостей:

```powershell
python -m pip install -r requirements.txt
```

## Настройка переменных окружения

Создать файл `.env` на основе `.env.example`.

Заполнить необходимые параметры:

```dotenv
YOUGILE_BASE_URL=https://yougile.com/api-v2
YOUGILE_TOKEN=
YOUGILE_PROJECT_ID=
YOUGILE_BOARD_ID=
YOUGILE_COLUMN_ID=
YOUGILE_UI_LOGIN=
YOUGILE_UI_PASSWORD=
```

Для выполнения тестов необходимы действующие учётные данные и идентификаторы тестового проекта YouGile.

Файл `.env` не публикуется в GitHub.

## Запуск тестов

Все 11 автотестов:

```powershell
python -m pytest -m "api or ui" -v
```

Только API:

```powershell
python -m pytest -m api -v
```

Только UI:

```powershell
python -m pytest -m ui -v
```

## Allure-отчёт

Формирование результатов тестирования:

```powershell
python -m pytest -m "api or ui" --alluredir=allure-results --clean-alluredir
```

Просмотр отчёта:

```powershell
allure serve allure-results
```

Генерация статического HTML:

```powershell
allure generate allure-results -o allure-report --clean
```

Для просмотра отчёта требуется установленный Allure Commandline.

## Результаты автоматизации

Контрольный прогон 10.12.2026:

- Всего тестов: 11
- API-тесты: 6
- UI-тесты: 5
- Успешно: 11
- Ошибок: 0
- Успешность: 100%
- Время выполнения: 75,95 секунды

Результаты сформированы с помощью Pytest и Allure.
Все 11 тестов завершились со статусом passed.

## Дополнительные материалы

В проекте представлены:
- Postman-коллекция для проверки YouGile REST API;
- XLSX-документация;
- автоматизированные тесты и Page Object;
- результаты тестирования в Allure.

## Примечания

Тесты выполняются на специально подготовленных данных учебного проекта YouGile.

Перед запуском необходимо настроить переменные окружения.

Результаты могут зависеть от доступности сервиса и состояния тестовых данных.
