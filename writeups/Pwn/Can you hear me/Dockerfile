FROM ubuntu:latest

ENV DEBIAN_FRONTEND=noninteractive

RUN apt update && apt install -y socat

WORKDIR /app

COPY ./can-you-hear-me .
COPY ./flag.txt .


RUN chmod +x can-you-hear-me

RUN chown -R root:root /app/*
RUN chmod -R o-w /app/*
RUN chown -R root:root /app/flag.txt
RUN chmod -R o-w /app/flag.txt

RUN useradd ctf
USER ctf

ENTRYPOINT socat TCP4-LISTEN:2727,fork,reuseaddr EXEC:/app/can-you-hear-me