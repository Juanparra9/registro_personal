from django import forms  # Importamos el módulo forms de Django
from .models import Persona  # Importamos el modelo Persona


class PersonaForm(forms.ModelForm):
    class Meta:
        model = Persona
        fields = ['id_persona', 'nombre', 'apellido', 'numero_cedula', 'correo_electronico']
        # No se incluye 'fecha_de_registro' porque se crea automáticamente
        
        # Personaliza los widgets las apariencia de los campos
        widgets = {
            'id_persona': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ID Persona'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido'}),
            'numero_cedula': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Cédula'}),
            'correo_electronico': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
        }
        
        # Personaliza las etiquetas
        labels = {
            'id_persona': 'ID Persona',
            'nombre': 'Nombre',
            'apellido': 'Apellido',
            'numero_cedula': 'Número de Cédula',
            'correo_electronico': 'Correo Electrónico',
        }