from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Configura como se ven los posts en el panel de administracion."""

    list_display = ('titulo', 'autor', 'estado', 'fecha_creacion')
    list_filter = ('estado', 'autor')
    search_fields = ('titulo', 'contenido')
    readonly_fields = ('fecha_creacion',)
