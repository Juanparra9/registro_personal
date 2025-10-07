from django.urls import path
from . import views  # Importamos las vistas de la aplicación

app_name = 'personas'  # Namespace para las URLs

urlpatterns = [
    path('', views.lista_personas, name='lista'),
    path('nuevo/', views.create_persona, name='nuevo'),
    path('editar/<int:pk>/', views.edit_persona, name='editar'),
    path('eliminar/<int:pk>/', views.delete_persona, name='eliminar'),
]