FROM python:3.15-alpine3.24

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000
CMD waitress-serve wsgi:app
