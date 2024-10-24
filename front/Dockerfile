FROM node:20.17.0

WORKDIR /app

COPY ./package.json /app/

RUN apt update \
    && yarn

COPY . /app/
