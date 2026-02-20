# Автоматизация тестирования selectel.ru (Задание 2)

## Используемые инструменты
- Python 3.10
- Pytest — фреймворк для запуска тестов
- Playwright — инструмент автоматизации браузера

## Реализованные проверки
1. `test_homepage_title` — главная страница загружается, заголовок содержит "Selectel"
2. `test_login_button_is_visible` — кнопка "Войти" видна на главной странице
3. `test_registration_page_opens` — страница регистрации открывается корректно
4. `test_invalid_password_shows_error` — негативный тест: пароль только из букв вызывает ошибку валидации

## Как запустить локально

### 1. Установить зависимости
```bash
pip install pytest playwright pytest-playwright
playwright install chromium
```

### 2. Запустить тесты
```bash
pytest test_selectel.py -v
```

### 3. Запустить с открытым браузером
```bash
pytest test_selectel.py -v --headed
```