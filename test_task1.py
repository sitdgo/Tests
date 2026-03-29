import pytest


# === Наши тестируемые функции ===
def filter_geo_logs(logs: list, country: str) -> list:
    return [log for log in logs if list(log.values())[0][1] == country]


def get_unique_ids(ids_dict: dict) -> list:
    unique_ids = set()
    for ids in ids_dict.values():
        unique_ids.update(ids)
    return sorted(list(unique_ids))


def get_max_volume_channel(stats_dict: dict) -> str:
    return max(stats_dict, key=stats_dict.get)


# === Тесты с использованием Pytest ===

@pytest.mark.parametrize(
    'country, expected_len',
    (
            ('Россия', 2),
            ('Индия', 1),
            ('США', 0)
    )
)
def test_filter_geo_logs(country, expected_len):
    geo_logs = [
        {'visit1': ['Москва', 'Россия']},
        {'visit2': ['Дели', 'Индия']},
        {'visit3': ['Владимир', 'Россия']},
        {'visit4': ['Лиссабон', 'Португалия']},
        {'visit5': ['Париж', 'Франция']}
    ]
    result = filter_geo_logs(geo_logs, country)
    assert len(result) == expected_len, f'Ожидалось {expected_len} записей, получено {len(result)}'


def test_get_unique_ids():
    ids = {'user1': [213, 213, 213, 15, 213],
           'user2': [54, 54, 119, 119, 119],
           'user3': [213, 98, 98, 35]}
    expected = [15, 35, 54, 98, 119, 213]
    result = get_unique_ids(ids)
    assert result == expected, 'Список уникальных ID сформирован неверно'


def test_get_max_volume_channel():
    stats = {'facebook': 55, 'yandex': 120, 'vk': 115, 'google': 99, 'email': 42, 'ok': 98}
    result = get_max_volume_channel(stats)
    assert result == 'yandex', f'Ожидался yandex, а получен {result}'
