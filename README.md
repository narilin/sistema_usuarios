¿Cómo crear el entorno virtual?
Para poder crear el entorno virtual se utiliza el comando "python -m venv .venv"
en la terminal y para poderla activar, ya seria con el comando "source .venv/Scripts/activate"
y en la terminal nos va aparecer (.venv), ahí ya sabemos que esta activa

¿Como instalar dependencias?
Cuando tenemos el entorno virtual activo, en la terminal ejecutamos este codigo "pip install -r requirements.txt", esto nos ayuda a instalar todas las dependencias que necesitamos, en nuestro proyecto dontenv

¿Como ejecutar el proyecto?
Con este comando la terminal "python main.py" se nos va ejecutar nuestro proyecto

¿Qué son los módulos y paquetes?
Un módulo es un archivo .py con funciones adentro. Un paquete es una carpeta que agrupa varios módulos y tiene un archivo __init__.py. Sirven para organizar el código y que cada archivo tenga una sola tarea.

¿Para qué sirven las variables de entorno?
Guardan datos de configuración por fuera del código en un archivo .env. Así, si el proyecto se sube a GitHub, esos datos no quedan expuestos públicamente.