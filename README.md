# Blog Django

Blog web desarrollado con Django.

**Autor:** Facundo Leyria

## Descripción

Este repositorio contiene un blog hecho con Django para el curso de Coderhouse (Preentregas 7 a 10).
Incluye el proyecto `blog_project`, en español y con la zona horaria de Buenos Aires, y la aplicación `posts`, con páginas HTML, estilos CSS y posts con imágenes guardados en una base de datos SQLite. Los posts se crean, editan y eliminan desde el propio sitio o desde el panel de Django.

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

La página de inicio muestra solamente los posts con estado **Publicado**.

`db.sqlite3` no se sube al repositorio, así que cada persona crea su propia base y su propio superusuario.

## Modelo Post

| Campo | Tipo | Detalle |
|---|---|---|
| `titulo` | `CharField` | Título del post |
| `contenido` | `TextField` | Texto del post |
| `autor` | `CharField` | Nombre del autor |
| `fecha_creacion` | `DateTimeField` | Se completa sola con `auto_now_add=True` |
| `estado` | `CharField` | Borrador, Publicado o Archivado (`choices`) |
| `imagen` | `ImageField` | Opcional. Se guarda en `media/posts/` |

## Operaciones CRUD

| Operación | Ruta | Vista |
|---|---|---|
| Listar | `/posts/` | `lista_posts` |
| Ver detalle | `/posts/<id>/` | `detalle_post` |
| Crear | `/posts/crear/` | `crear_post` |
| Editar | `/posts/<id>/editar/` | `editar_post` |
| Eliminar | `/posts/<id>/eliminar/` | `eliminar_post` |

El listado muestra los posts publicados y tiene pestañas para ver los borradores y los archivados. Antes de eliminar un post, el sitio pide confirmación.

Crear y editar usan `PostForm` (`posts/forms.py`), un `ModelForm` basado en el modelo `Post`.

## Manejo de imágenes

- **Dependencia nueva:** Pillow, necesaria para usar `ImageField`. Se instala con `pip install -r requirements.txt`.
- **Modelo:** `imagen = models.ImageField(upload_to='posts/', null=True, blank=True)`.
- **`settings.py`:** `MEDIA_URL = '/media/'` y `MEDIA_ROOT = BASE_DIR / 'media'` definen desde qué URL se ven las imágenes y en qué carpeta se guardan.
- **`blog_project/urls.py`:** con `static()` sirve los archivos de `media/` durante el desarrollo.
- **Formulario:** `post_form.html` usa `enctype="multipart/form-data"` y las vistas reciben la imagen con `request.FILES`.
- **Templates:** la imagen se muestra solo si el post tiene una (`{% if post.imagen %}`).

La carpeta `media/` no se sube al repositorio porque contiene archivos cargados por cada usuario. Django la crea sola al subir la primera imagen.

### Cómo probar la carga de imágenes

1. Levantar el servidor y entrar a http://127.0.0.1:8000/posts/crear/
2. Completar los campos, elegir una imagen y tocar **Crear post**.
3. Se abre el detalle del post con la imagen.
4. Con **Editar** se puede cambiar o quitar la imagen.

## Páginas del sitio

| Ruta | Vista | Template |
|---|---|---|
| `/` | `inicio` | `posts/inicio.html` |
| `/posts/` | `lista_posts` | `posts/lista_posts.html` |
| `/posts/<id>/` | `detalle_post` | `posts/detalle_post.html` |
| `/posts/crear/` y `/posts/<id>/editar/` | `crear_post` y `editar_post` | `posts/post_form.html` |
| `/posts/<id>/eliminar/` | `eliminar_post` | `posts/post_confirm_delete.html` |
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
    ├── forms.py                -> formulario PostForm
    ├── admin.py                -> configuración del panel admin
    ├── migrations/             -> migraciones de la base de datos
    ├── fixtures/               -> posts de ejemplo
    ├── urls.py                 -> rutas de la app
    ├── views.py                -> vistas
    ├── templates/posts/        -> templates HTML
    └── static/posts/css/       -> estilos.css
```

## Aplicaciones

- `posts`: aplicación que maneja las páginas y publicaciones del blog.
