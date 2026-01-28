# Task Manager (Pet Project)

Простой, но полноценный менеджер задач, созданный для демонстрации навыков backend-разработки на Python и Django. Проект реализует полный цикл работы с веб-приложением: от моделей базы данных до REST API и контейнеризации.

## Стек технологий

*   **Язык:** Python 3.10+
*   **Framework:** Django 4.2
*   **API:** Django REST Framework (DRF)
*   **База данных:** SQLite
*   **Интерфейс:** Django Templates + Bootstrap 5
*   **Контейнеризация:** Docker, Docker Compose

## Функциональность

1.  **Web-интерфейс:**
    *   Просмотр списка задач
    *   Создание, редактирование и удаление задач (CRUD)
    *   Фильтрация по статусу (визуальная)
2.  **REST API:**
    *   Полный CRUD для задач по адресу `/api/tasks/`
3.  **Админ-панель:**
    *   Управление всеми данными через стандартную админку Django

## Установка и запуск

### Вариант 1: С использованием Docker (Рекомендуемый)

Убедитесь, что у вас установлены Docker и Docker Compose.

1.  **Клонируйте репозиторий:**
    ```bash
    git clone <ссылка_на_ваш_репозиторий>
    cd <папка_проекта>
    ```

2.  **Запустите проект:**
    ```bash
    docker-compose up --build
    ```
    Приложение будет доступно по адресу: http://localhost:8000

    *Примечание: Миграции базы данных применяются автоматически при запуске контейнера.*

### Вариант 2: Локальный запуск (без Docker)

1.  **Создайте виртуальное окружение и активируйте его:**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/MacOS
    source venv/bin/activate
    ```

2.  **Установите зависимости:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Примените миграции:**
    ```bash
    python src/manage.py migrate
    ```

4.  **Создайте суперпользователя (для доступа в админку):**
    ```bash
    python src/manage.py createsuperuser
    ```

5.  **Запустите сервер:**
    ```bash
    python src/manage.py runserver
    ```

## Структура проекта

```
project/
├── Dockerfile              # Инструкции для сборки образа
├── docker-compose.yml      # Конфигурация запуска сервисов
├── requirements.txt        # Зависимости Python
├── src/                    # Исходный код
│   ├── manage.py           # Утилита управления Django
│   ├── config/             # Конфигурация проекта (settings, urls)
│   └── apps/               # Приложения проекта
│       └── tasks/          # Приложение "Менеджер задач" (Основная логика)
│           ├── migrations/ # Миграции БД
│           ├── templates/  # HTML шаблоны
│           ├── admin.py    # Настройки админки
│           ├── models.py   # Модели данных
│           ├── serializers.py # Сериализаторы DRF
│           ├── urls.py     # Маршруты приложения
│           └── views.py    # Представления (Views)
```
