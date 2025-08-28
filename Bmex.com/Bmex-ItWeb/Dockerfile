# Bmex-ItWeb/Dockerfile
# Usamos una imagen base de Python 3.11
FROM python:3.13.6-alpine3.22

# Establecemos el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiamos el archivo de requisitos y los instalamos

RUN apk update \
	&& apk add --no-cache gcc musl-dev postgresql-dev python3-dev libffi-dev \ 
	&& pip install --upgrade pip

COPY ./requirements.txt ./


RUN pip install --no-cache-dir -r requirements.txt

# Copiamos todo el código del proyecto al contenedor
COPY ./ ./

# Expone el puerto 8000 para la aplicación
EXPOSE 8000
EXPOSE 5432
#Comando para ejecutar el servidor Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "ITINV.wsgi:application"]
