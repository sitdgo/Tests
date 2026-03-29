from time import sleep

import pytest
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


@pytest.fixture
def driver():
    """Фикстура для запуска и закрытия браузера (как в test_dtf.py)"""
    driver = Chrome()
    yield driver
    driver.close()


def test_yandex_auth(driver):
    """Тест авторизации на Яндексе"""
    driver.get('https://passport.yandex.ru/auth/')
    sleep(5)  # Ждем загрузки страницы (как в материалах лекции)

    # Находим поле логина и вводим данные
    login_field = driver.find_element(By.ID, 'passp-field-login')
    login_field.send_keys('tvoj_test_login@yandex.ru')  # Впиши любой тестовый логин
    login_field.send_keys(Keys.ENTER)

    sleep(5)  # Ждем прогрузки следующего окна

    assert 'auth' in driver.current_url, 'URL авторизации изменился некорректно'
