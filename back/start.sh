#!/bin/bash
sleep 5
python manage.py makemigrations
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
#uwsgi --chdir /server/account --socket localhost:8000 --module account.wsgi:application --py-autoreload 1
