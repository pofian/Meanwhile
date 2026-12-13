FROM python:3.12-slim

WORKDIR /app

COPY community-service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY community-service/app ./app
COPY shared ./shared
COPY database ./database

ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1

EXPOSE 5000

CMD ["python", "app/app.py"]