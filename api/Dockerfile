# Imagen oficial ligera con versión específica (práctica DevSecOps)
FROM python:3.12-alpine

WORKDIR /app

# Instalar curl para que funcione el healthcheck en el contenedor
RUN apk add --no-cache curl

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

# Puerto interno de la API (no se expone al host en compose.yaml)
EXPOSE 5000

CMD ["python", "src/app.py"]