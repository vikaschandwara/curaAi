# Base Image
FROM ubuntu:24.04

# Prevent interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Python settings
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Update Ubuntu and install Python
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        python3 \
        python3-pip \
        python3-venv \
        python3-dev \
        build-essential \
        curl \
        ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# Create application directory
WORKDIR /app

# Copy dependency list
COPY requirements.txt .

# Install Python packages
RUN python3 -m pip install --break-system-packages --no-cache-dir -r requirements.txt

# Copy application source
COPY . .

# Backend port
EXPOSE 8000

# Start FastAPI
CMD ["python3", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
