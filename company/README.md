# Структура компании

Django-приложение для отображения структуры компании

## Подготовка

В файле company/company/setting.py указать данные для подключения к бд в
блоке 

    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": "company",
            "USER": "postgres",
            "PASSWORD": "123",
            "HOST": "localhost",
            "PORT": "5432",
        }
    }

## Запуск

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py generate_data
python manage.py runserver