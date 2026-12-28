# Blog Django

Blog web desarrollado con Django.

**Autor:** Facundo Leyria

## Descripción

Este repositorio contiene un blog hecho con Django para el curso de Coderhouse (Preentregas 7, 8 y 9).
Incluye el proyecto `blog_project`, en español y con la zona horaria de Buenos Aires, y la aplicación `posts`, con páginas HTML, estilos CSS y posts guardados en una base de datos SQLite que se administran desde el panel de Django.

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

Crear la base de datos (genera el archivo local `db.sqlite3`):

```bash
python manage.py migrate
```

Cargar los posts de ejemplo (opcional):

```bash
python manage.py loaddata posts_ejemplo
```

## Ejecutar el servidor

```bash
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/

Para detener el servidor: `Ctrl + C`.

## Cómo entrar al panel admin

1. Crear un superusuario y completar nombre de usuario, email y contraseña:

```bash
python manage.py createsuperuser
```

2. Levantar el servidor con `python manage.py runserver`.
3. Entrar a http://127.0.0.1:8000/admin/ con ese usuario.
4. En **Posts** se pueden crear, editar, filtrar y eliminar publicaciones.

El sitio muestra solamente los posts con estado **Publicado**. Los que están en Borrador o Archivado se ven solo en el admin.

`db.sqlite3` no se sube al repositorio, así que cada persona crea su propia base y su propio superusuario.

## Modelo Post

| Campo | Tipo | Detalle |
|---|---|---|
| `titulo` | `CharField` | Título del post |
| `contenido` | `TextField` | Texto del post |
| `autor` | `CharField` | Nombre del autor |
| `fecha_creacion` | `DateTimeField` | Se completa sola con `auto_now_add=True` |
| `estado` | `CharField` | Borrador, Publicado o Archivado (`choices`) |

## Páginas del sitio

| Ruta | Vista | Template |
|---|---|---|
| `/` | `inicio` | `posts/inicio.html` |
| `/posts/` | `lista_posts` | `posts/lista_posts.html` |
| `/acerca/` | `acerca` | `posts/acerca.html` |

El recorrido es siempre **ruta -> vista -> modelo -> template -> estático**: `blog_project/urls.py` incluye las rutas de `posts/urls.py`, cada ruta llama a una función de `posts/views.py`, la vista consulta los posts con el ORM y los envía al template con `render()`.

Las páginas de inicio y de posts muestran datos de la base con esta consulta:

```python
Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
```

Todos los templates heredan de `posts/base.html`, que tiene el menú, el pie y el enlace al CSS.

## Estructura

```
blog_django/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── blog_project/               -> configuración del proyecto (settings.py, urls.py)
└── posts/                      -> app principal del blog
    ├── models.py               -> modelo Post
    ├── admin.py                -> configuración del panel admin
    ├── migrations/             -> migraciones de la base de datos
    ├── fixtures/               -> posts de ejemplo
    ├── urls.py                 -> rutas de la app
    ├── views.py                -> vistas
    ├── templates/posts/        -> base.html, inicio.html, lista_posts.html, acerca.html
    └── static/posts/css/       -> estilos.css
```

## Aplicaciones

- `posts`: aplicación que maneja las páginas y publicaciones del blog.
