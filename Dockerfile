FROM python:3.11-alpine

LABEL description="Модульна контрольна 2 - Городинець"

ENV STUDENT_NAME=Gorodynets

RUN mkdir /gorodynets

COPY env_var.py /gorodynets/env_var.py
COPY 4_gorodynets.py /gorodynets/4_gorodynets.py

WORKDIR /gorodynets

CMD ["sh"]