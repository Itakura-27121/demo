FROM python:3.12

ENV PYTHONUNBUFFERED 1

WORKDIR /server

COPY requirements.txt /server/

RUN pip install --upgrade pip \
    && pip install django-cors-headers \
    && pip install -r requirements.txt

COPY . /server/   
