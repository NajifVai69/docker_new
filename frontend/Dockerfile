FROM python:3.11-slim
WORKDIR /app/frontend
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY main.py .
CMD ["sh", "-c", "python main.py && tail -f /dev/null"]
