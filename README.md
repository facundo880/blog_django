# Blog Django

Proyecto base de un blog web desarrollado con Django.

**Autor:** Facundo Leyria

## Descripción

Este repositorio contiene la estructura inicial de un proyecto Django para construir un blog (Preentrega 7 del curso de Coderhouse).
Incluye la configuración base del proyecto (`blog_project`), en español y con la zona horaria de Buenos Aires, y una aplicación llamada `posts`.

## Instalación

Requiere Python 3.12 o superior.

Clonar el repositorio:

```bash
git clone https://github.com/facundo880/blog_django.git
```

Entrar a la carpeta del proyecto:

```bash
cd blog_django
```

Crear el entorno virtual:

```bash
python -m venv venv
```

Activar el entorno virtual en Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecutar el servidor

```bash
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/

Para detener el servidor: `Ctrl + C`.

Al iniciar puede aparecer un aviso de migraciones pendientes. No impide que el servidor funcione; para aplicarlas: `python manage.py migrate`.

## Estructura

```
blog_django/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── blog_project/   -> configuración del proyecto (settings.py, urls.py, asgi.py, wsgi.py)
└── posts/          -> app principal del blog
```

## Aplicaciones

- `posts`: aplicación inicial para manejar las publicaciones del blog.
