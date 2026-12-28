from django.shortcuts import render

# Posts de ejemplo en memoria: todavia no se usa base de datos
POSTS = [
    {
        'titulo': 'Primeros pasos con Python',
        'contenido': 'Cómo instalar Python y escribir tu primer script.',
        'tags': ['Python', 'Principiantes'],
    },
    {
        'titulo': 'Qué es la inteligencia artificial',
        'contenido': 'Una introducción simple a la IA y sus usos.',
        'tags': ['IA', 'Python'],
    },
    {
        'titulo': 'Programación orientada a objetos',
        'contenido': 'Clases, objetos, atributos y métodos en Python.',
        'tags': ['Python', 'POO'],
    },
]


def inicio(request):
    """Pagina de inicio del blog."""
    return render(request, 'posts/inicio.html')


def lista_posts(request):
    """Lista de posts de ejemplo."""
    return render(request, 'posts/lista_posts.html', {'posts': POSTS})


def acerca(request):
    """Pagina con informacion del autor y del sitio."""
    return render(request, 'posts/acerca.html')
