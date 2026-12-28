# Blog Django

Blog web desarrollado con Django.

**Autor:** Facundo Leyria

## Descripción

Este repositorio contiene un blog hecho con Django para el curso de Coderhouse (Preentregas 7 y 8).
Incluye el proyecto `blog_project`, en español y con la zona horaria de Buenos Aires, y la aplicación `posts`, con páginas HTML, herencia de templates y estilos CSS.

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

## Páginas del sitio

| Ruta | Vista | Template |
|---|---|---|
| `/` | `inicio` | `posts/inicio.html` |
| `/posts/` | `lista_posts` | `posts/lista_posts.html` |
| `/acerca/` | `acerca` | `posts/acerca.html` |

El recorrido es siempre **ruta -> vista -> template -> estático**: `blog_project/urls.py` incluye las rutas de `posts/urls.py`, cada ruta llama a una función de `posts/views.py`, la función devuelve un template con `render()` y el template carga `estilos.css`.

Todos los templates heredan de `posts/base.html`, que tiene el menú, el pie y el enlace al CSS. Los posts son datos de ejemplo escritos en `views.py`: todavía no se usa base de datos.

## Estructura

```
blog_django/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── blog_project/               -> configuración del proyecto (settings.py, urls.py)
└── posts/                      -> app principal del blog
    ├── urls.py                 -> rutas de la app
    ├── views.py                -> vistas
    ├── templates/posts/        -> base.html, inicio.html, lista_posts.html, acerca.html
    └── static/posts/css/       -> estilos.css
```

## Aplicaciones

- `posts`: aplicación que maneja las páginas y publicaciones del blog.
