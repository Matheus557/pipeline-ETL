FROM python:3.11

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY app/ .

# CMD ["python", "main.py"]

# Para manter o container rodando para fins de desenvolvimento
CMD ["tail", "-f", "/dev/null"]