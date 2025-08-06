
# Usamos la imagen de Python 3.11 
FROM python:3.11-slim

# Directorio de trabajo
WORKDIR /app

# Copiamos los archivos necesarios
COPY requirements.txt .

# Instalamos las dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el codigo fuente de la app al contenedor
COPY ./app /app

# Exponemos el puerto 8000 (puerto por defecto de uvicorn)
EXPOSE 8000

# Comando para ejecutar la aplicación
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
