from django.db import models


class Post(models.Model):
    """Representa una publicacion del blog."""

    # Estados posibles: (valor guardado en la base, texto que se muestra)
    ESTADOS = [
        ('borrador', 'Borrador'),
        ('publicado', 'Publicado'),
        ('archivado', 'Archivado'),
    ]

    titulo = models.CharField('título', max_length=200)
    contenido = models.TextField('contenido')
    autor = models.CharField('autor', max_length=100)
    fecha_creacion = models.DateTimeField('fecha de creación', auto_now_add=True)
    estado = models.CharField('estado', max_length=10, choices=ESTADOS, default='borrador')
    imagen = models.ImageField(upload_to='posts/', null=True, blank=True)

    class Meta:
        ordering = ['-fecha_creacion']
        verbose_name = 'post'
        verbose_name_plural = 'posts'

    def __str__(self):
        return self.titulo
