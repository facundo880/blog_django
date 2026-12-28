from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post


def inicio(request):
    """Pagina de inicio: muestra los ultimos 3 posts publicados."""
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")[:3]
    return render(request, "posts/inicio.html", {"posts": posts})


def acerca(request):
    """Pagina con informacion del autor y del sitio."""
    return render(request, "posts/acerca.html")


def lista_posts(request):
    """READ: lista los posts publicados. Con ?estado= muestra borradores o archivados."""
    estados = dict(Post.ESTADOS)
    estado = request.GET.get("estado", "publicado")
    if estado not in estados:
        estado = "publicado"
    posts = Post.objects.filter(estado=estado).order_by("-fecha_creacion")
    context = {
        "posts": posts,
        "estados": Post.ESTADOS,
        "estado_actual": estado,
    }
    return render(request, "posts/lista_posts.html", context)


def detalle_post(request, pk):
    """READ: muestra un post completo, con su imagen si tiene."""
    post = get_object_or_404(Post, pk=pk)
    return render(request, "posts/detalle_post.html", {"post": post})


def crear_post(request):
    """CREATE: muestra el formulario vacio y guarda el post nuevo."""
    if request.method == "POST":
        # request.FILES trae la imagen; sin esto no se guardaria
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save()
            messages.success(request, "El post se creó correctamente.")
            return redirect("posts:detalle_post", pk=post.pk)
    else:
        form = PostForm()
    return render(request, "posts/post_form.html", {"form": form})


def editar_post(request, pk):
    """UPDATE: muestra el formulario con los datos actuales y guarda los cambios."""
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Los cambios se guardaron.")
            return redirect("posts:detalle_post", pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, "posts/post_form.html", {"form": form, "post": post})


def eliminar_post(request, pk):
    """DELETE: pide confirmacion (GET) y elimina el post (POST)."""
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        post.delete()
        messages.success(request, "El post se eliminó.")
        return redirect("posts:lista_posts")
    return render(request, "posts/post_confirm_delete.html", {"post": post})
