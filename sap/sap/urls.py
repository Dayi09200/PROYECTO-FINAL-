"""
URL configuration for sap project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from hotel.views import hotel
from webapp.views import inicio

from hotel.views import eliminar_habitt

from hotel.views import crear_habitt

from hotel.views import editar_habitt

from hotel.views import detalle_habitacion

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hotel/', hotel),
    path('inicio/', inicio, name='inicio'),
    path('crear/', crear_habitt, name='crear_habitt'),
    path('detalle/<int:habitacion_id>/', detalle_habitacion, name='detalle_habitt'),
    path('editar/<int:id>/', editar_habitt, name='editar_habitt'),
    path('eliminar/<int:id>/', eliminar_habitt, name='eliminar_habitt'),
]
