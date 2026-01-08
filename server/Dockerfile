FROM python:3.10-slim

WORKDIR /app

# System deps
RUN apt-get update && apt-get install -y gcc g++ && rm -rf /var/lib/apt/lists/*

# Create persistent virtual env location
ENV VENV_PATH=/venv
RUN python3 -m venv $VENV_PATH
ENV PATH="$VENV_PATH/bin:$PATH"

# Install dependencies FIRST (cached & persistent)
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy backend code (won’t break cache)
COPY . /app
