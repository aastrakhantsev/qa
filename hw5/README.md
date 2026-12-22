# ДЗ 5

Задание:
```
- Используя любой язык программирования реализовать проект для тестирования Web сайтов.

- В проекте должны применяться необходимые паттерны проектирования.

- Необходимо выбрать 3 задачи на сайте http://www.uitestingplayground.com/home и автоматизировать проверки
```

# Отчет

Автоматизировал 3 задачи с uitestingplayground.com. Проект на Python
(pytest + Selenium), используется паттерн **Page Object Model** — логика
страниц вынесена в отдельные классы, а тесты работают с ними на уровне
«открой страницу, нажми кнопку, проверь результат».

## Структура

```
hw5/
├── pytest.ini         # настройки pytest: искать тесты в tests/
├── requirements.txt   # зависимости
├── README.md          # этот файл
├── images/
│   └── result.png     # скриншот Allure-отчета
├── tests/             # вся тестовая система
│   ├── conftest.py    #   фикстура браузера (запуск/остановка Chrome)
│   ├── pages/         #   Page Objects (паттерн POM)
│   │   ├── base_page.py             # общий базовый класс
│   │   ├── dynamic_id_page.py       # страница Dynamic ID
│   │   ├── class_attribute_page.py  # страница Class Attribute
│   │   └── hidden_layers_page.py    # страница Hidden Layers
│   └── test_*.py      #   сами тесты
├── allure-results/    # сырые результаты Allure (генерируются)
└── allure-report/     # HTML-отчет Allure (генерируется)
```

## Какие задачи автоматизированы

1. **Dynamic ID** — кнопка с динамическим id. Проверяется, что кнопка
   кликается по тексту/классу, а не по id, и что id меняется при перезагрузке.
   http://www.uitestingplayground.com/dynamicid

2. **Class Attribute** — кнопка находится по классу `btn-primary` (не по
   точному совпадению), после клика появляется alert `Primary button pressed`.
   http://www.uitestingplayground.com/classattr

3. **Hidden Layers** — зеленую кнопку нельзя кликнуть дважды: после первого
   клика новый слой перекрывает ее, повторный клик не создает лишний слой.
   http://www.uitestingplayground.com/hiddenlayers

## Как запустить тесты

Требуется Python 3.8+ и Chrome.

```
cd hw5
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt   # pytest, selenium, allure-pytest
pytest
```

## Allure-отчет

Требуется установленный [Allure CLI](https://allure.qatools.ru/).

Прогнать тесты с сохранением результатов:

```
pytest --alluredir=allure-results
```

Собрать HTML-отчет:

```
allure generate allure-results -o allure-report --clean
allure open allure-report
```

Результаты Allure пишутся в папку `allure-results/`, отчет — в `allure-report/`.
Обе папки генерируются и лежат рядом с `tests/` (в корне `hw5/`).

## Результат

Все 5 тестов прошли успешно:

![Allure report](images/result.png)