# 1. Usar una imagen oficial de Python ligera
FROM python:3.10-slim

# 2. Definir el directorio de trabajo dentro del contenedor
WORKDIR /code

# 3. Copiar las dependencias y el código
COPY ./requirements.txt /code/requirements.txt
COPY ./app /code/app

# 4. Instalar librerías de Python
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# 5. Instalar los navegadores de Playwright y sus dependencias de sistema (crítico para Linux en la nube)
RUN playwright install chromium
RUN playwright install-deps chromium

# 6. Exponer el puerto de la API
EXPOSE 8000

# 7. Comando para arrancar el servidor
# 7. Comando para arrancar el servidor (Adaptable a la nube o local)
CMD sh -c "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"