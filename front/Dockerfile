FROM node:22.9.0

WORKDIR /app

RUN apk update \
    && yarn add axios \
    && yarn add aws-sdk --save \
    && yarn add amazon-cognito-identity-js --save \
    && yarn add vuex \
    && yarn add aws-amplify \
    && yarn add @aws-amplify/ui-vue

COPY . /server/   
