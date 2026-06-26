
from django.shortcuts import render

from hotel.models import Habitat


def inicio(request):
    lista_habitaciones = Habitat.objects.all()
    return render(request, 'bienvenido.html',{'habitaciones': lista_habitaciones})


