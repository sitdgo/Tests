import pytest
import requests

TOKEN = 'y0__xCOobXQBxjblgMgoq_P4hXcSs9_jwmupO_aJDBzIfbmt9ycMQ'  # токен Яндекс Диска
URL = 'https://cloud-api.yandex.net/v1/disk/resources'


@pytest.fixture
def headers():
    """Фикстура для передачи заголовков авторизации"""
    return {'Authorization': f'OAuth {TOKEN}'}


def test_create_folder_success(headers):
    """Позитивный тест: Создание папки и проверка ее наличия"""
    params = {'path': 'QA_Test_Folder'}

    # 1. Создаем папку
    res_create = requests.put(URL, headers=headers, params=params)
    assert res_create.status_code == 201, 'Ошибка при создании папки (код не 201)'

    # 2. Проверяем, что папка появилась
    res_check = requests.get(URL, headers=headers, params=params)
    assert res_check.status_code == 200, 'Папка не найдена на диске (код не 200)'

    # Очистка (Удаляем папку после теста)
    requests.delete(URL, headers=headers, params={'path': 'QA_Test_Folder', 'permanently': 'true'})


def test_create_folder_unauthorized():
    """Негативный тест: Попытка создать папку с неверным токеном"""
    bad_headers = {'Authorization': 'OAuth invalid_token_123'}
    params = {'path': 'QA_Test_Folder'}

    res = requests.put(URL, headers=bad_headers, params=params)
    assert res.status_code == 401, 'API должен возвращать ошибку 401 при неверном токене'
