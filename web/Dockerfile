# Usar una imagen base de Python 3.10 slim
FROM python:3.10-slim

# Establecer el directorio de trabajo dentro del contenedor
WORKDIR /web

# Copiar el archivo requirements.txt para instalar las dependencias
COPY ./webCoding/requirements.txt .

# Instalar las dependencias del proyecto
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código de la aplicación al contenedor
COPY . .

# Exponer el puerto 5000 para la aplicación Flask
EXPOSE 5000

# Comando para iniciar la aplicación Flask
CMD ["python", "-m", "webCoding.index"]
