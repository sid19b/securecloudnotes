FROM python:3.11-slim

WORKDIR /app

# Install system deps (important for MySQL client, JWT, etc.)
RUN apt-get update && apt-get install -y \
    build-essential \
    libssl-dev \
    default-mysql-client \
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt
#Used for checking mysql container/db is whether up or not
COPY wait-for-mysql.sh wait-for-mysql.sh

COPY . .

EXPOSE 5000

CMD ["./wait-for-mysql.sh","gunicorn", "--bind", "0.0.0.0:5000", "--access-logfile", "-", "run:app"]
