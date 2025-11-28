FROM python:3.11-slim

WORKDIR /app
COPY coletor.py /app

RUN pip install requests

CMD ["python", "coletor.py"]