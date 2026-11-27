# FROM python:3.11-slim

# WORKDIR /app

# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# COPY . .

# EXPOSE 5000

# CMD ["python", "app.py"]



FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

# gunicorn is a production server (Flask's built-in one is for development only).
# $PORT is provided by Render; falls back to 5000 locally.
CMD gunicorn --bind 0.0.0.0:${PORT:-5000} app:app
