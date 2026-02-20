import re
import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://selectel.ru/"


def test_homepage_title(page: Page):
    """Проверка что главная страница загружается и заголовок корректный"""
    page.goto(BASE_URL)
    expect(page).to_have_title(re.compile("Selectel", re.IGNORECASE))


def test_login_button_is_visible(page: Page):
    """Проверка что кнопка входа в панель управления видна на странице"""
    page.goto(BASE_URL)
    login_button = page.get_by_role("link", name=re.compile("Войти|Панель управления", re.IGNORECASE)).first
    expect(login_button).to_be_visible()


def test_registration_page_opens(page: Page):
    """Проверка что страница регистрации открывается"""
    page.goto("https://my.selectel.ru/registration")
    expect(page).to_have_url(re.compile("registration"))


def test_invalid_password_shows_error(page: Page):
    """Негативный тест: пароль только из букв должен показать ошибку валидации"""
    page.goto("https://my.selectel.ru/registration")
    page.get_by_label("Электронная почта").fill("wronguser@test.com")
    page.get_by_label("Придумайте пароль").fill("abcdefghijk")
    page.get_by_role("button", name="Создать аккаунт").click()
    error_message = page.locator("text=Используйте не менее 12 символов").first
    expect(error_message).to_be_visible()