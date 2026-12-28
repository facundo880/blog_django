from django.shortcuts import render

from .models import Post


def inicio(request):
    """Pagina de inicio: muestra los ultimos 3 posts publicados."""
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")[:3]
    context = {
        "posts": posts
    }
    return render(request, "posts/inicio.html", context)


def lista_posts(request):
    """Lista todos los posts publicados, del mas nuevo al mas viejo."""
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
    context = {
        "posts": posts
    }
    return render(request, "posts/lista_posts.html", context)


def acerca(request):
    """Pagina con informacion del autor y del sitio."""
    return render(request, "posts/acerca.html")
