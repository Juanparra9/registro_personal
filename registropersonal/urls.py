from django.contrib import admin
from django.urls import path, include
from personal.views import inicio  # Usa 'productos'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='inicio'),
    path('personas/', include('personal.urls')),  # URL 'personas/' pero app 'productos'
]