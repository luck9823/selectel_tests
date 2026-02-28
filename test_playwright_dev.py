import re
from playwright.sync_api import Page, expect


def test_playwright_homepage_title(page: Page):
    """Проверка заголовка на сайте playwright.dev"""
    # Шаг 1: Открываем страницу
    page.goto("https://playwright.dev/")

    # Шаг 2: Проверяем, что заголовок содержит слово Playwright
    expect(page).to_have_title(re.compile("Playwright"))