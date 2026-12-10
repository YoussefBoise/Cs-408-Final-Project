FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_NO_CACHE_DIR=1

WORKDIR /app

# Install Python dependencies.
COPY requirements.txt .

RUN python -m pip install --no-cache-dir \
    -r requirements.txt

# Copy application source code.
COPY . .

# Create writable directory and set non-root ownership.
RUN mkdir -p /app/staticfiles \
    && chown -R 10001:10001 /app

# Run as a non-root user.
USER 10001:10001

EXPOSE 8000

# Start the Django application using Gunicorn.
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2", "--access-logfile", "-"]