FROM python:3.9-slim

WORKDIR /app

COPY script.py /app/script.py
COPY data /home/data

RUN mkdir -p /home/data/output

CMD ["python", "script.py"]