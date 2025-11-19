# syntax=docker/dockerfile:1
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies (if needed). Add apt packages here.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy Locustfile (can be overridden at runtime via volume mount)
COPY locustfile.py ./

# Expose Locust Web UI port
EXPOSE 8089

# Environment variables for customization
ENV LOCUSTFILE_PATH=/app/locustfile.py \
    LOCUST_OPTS=""

# Default command runs Locust Web UI on 0.0.0.0
CMD locust -f "$LOCUSTFILE_PATH" --web-host 0.0.0.0 $LOCUST_OPTS
