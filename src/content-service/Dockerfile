FROM python:3.12-slim

WORKDIR /app

COPY content-service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY content-service/app ./app
COPY shared ./shared
COPY database ./database

ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1

EXPOSE 5001

CMD ["python", "app/app.py"]