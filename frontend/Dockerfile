# Imagen oficial base solicitada para el servicio frontend
FROM nginx:alpine

# Copiar configuración de proxy inverso hacia el servicio api
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copiar la interfaz web estática
COPY src/ /usr/share/nginx/html/

EXPOSE 80