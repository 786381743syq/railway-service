FROM alpine:latest

RUN apk update && apk add --no-cache python3 py3-pip
RUN pip3 install flask gunicorn

WORKDIR /app
COPY . /app

EXPOSE 8080

CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app:app"]
