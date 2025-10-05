from django.db import models  # Importamos el módulo models de Django


class Persona(models.Model):  # Modelo para representar una persona
    # Definimos los campos del modelo
    id_persona = models.CharField(max_length=100, unique=True)  # ID único de la persona
    nombre = models.CharField(max_length=100)  # Nombre de la persona
    apellido = models.CharField(max_length=100)  # Apellido de la persona
    numero_cedula = models.CharField(max_length=20, unique=True)  # Número de cédula
    correo_electronico = models.EmailField(max_length=254)  # Correo electrónico
    fecha_de_registro = models.DateField(auto_now_add=True)  # Fecha de registro (solo al crear)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    class Meta:
        db_table = 'personal'