# Ferflix - Buscador de Películas con Flask y SQLite
Programa hecho en python con el framework flask y SQLite, utiliza la API de OMDb para buscar películas
# Instalación
- crear un entorno en python, activalo y ejecutar el comando
```
pip install -r requirements.txt
```
la libreria utilizada es https://flask.palletsprojects.com
# Ejecución del programa
-inicializar parametros para el servidor de flask
-en mac:
```
export FLASK_APP=main.py
```
-en windows:
```
set FLASK_APP=main.py
```
-comando para ejecutar el servidor
```
flask --app main run
```
-comando para ejecutar el servidor en otro puerto diferente al de default que es el 5000
```
flask --app main run -p 5002
```
-comando para activar el servidor de flask en modo debug, no parar el servidor para ver los cambios
```
flask --app main --debug run
```
# Base de datos
- la base de datos SQLite se crea automaticamente al ejecutar la aplicación
- las tablas de comentarios y calificaciones se crean si no existen
- el path de la base de datos hay que pasarlo en el config
# Configuración
- crear un archivo config.py en la raiz del proyecto con los siguientes datos
```
SECRET_KEY="tu_secret_key"
ORIGIN_DATA="data/bd_peliculas.sqlite"
API_KEY="tu_apikey"
WEB_API="http://www.omdbapi.com/"
```
- para obtener una apikey registrarse en https://www.omdbapi.com/
