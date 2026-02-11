FROM python:3.11-slim
WORKDIR /app/backend
COPY requirements.txt .
RUN python3 -m venv venv \
    && ./venv/bin/pip install --upgrade pip \
    && ./venv/bin/pip install -r requirements.txt
COPY main.py .
CMD ["sh", "-c", "./venv/bin/python main.py && tail -f /dev/null"]
