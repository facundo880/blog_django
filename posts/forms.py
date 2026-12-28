from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    """Formulario para crear y editar posts, basado en el modelo Post."""

    class Meta:
        model = Post
        fields = ['titulo', 'contenido', 'autor', 'estado', 'imagen']
        widgets = {
            'contenido': forms.Textarea(attrs={'rows': 8}),
            'imagen': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
        }
        help_texts = {
            'imagen': 'Opcional. Formatos comunes: JPG, PNG o WebP.',
        }
