from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

from django.forms import modelform_factory
from django.shortcuts import render, redirect, get_object_or_404

from hotel.models import Habitat

from django.shortcuts import render, redirect, get_object_or_404
from django.forms import modelform_factory
from hotel.models import Habitat

from hotel.models import Cliente


def hotel(request):
    hotel= Habitat.objects.all()
    return render(request,'hotel.html', {'hotel':hotel})

# def listar_habitaciones(request):
#     return redirect('inicio')

# 1. CREAR HABITACIÓN
def crear_habitt(request):

    ClienteForm = modelform_factory(Cliente, fields='__all__')

    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inicio')  # Regresa al panel principal
    else:
        form = ClienteForm()
    return render(request, 'crear_cliente.html', {'form': form})

# 2. EDITAR HABITACIÓN
def editar_habitt(request, id):
    habitacion = get_object_or_404(Habitat, id=id)
    HabitacionForm = modelform_factory(Habitat, fields='__all__')
    if request.method == 'POST':
        form = HabitacionForm(request.POST, instance=habitacion)
        if form.is_valid():
            form.save()
            return redirect('inicio')  # Regresa al panel principal
    else:
        form = HabitacionForm(instance=habitacion)
    return render(request, 'editar_habitacion.html', {'form': form})


# 3. ELIMINAR HABITACIÓN
def eliminar_habitt(request, id):
    habitacion = get_object_or_404(Habitat, id=id)
    if request.method == 'POST':
        habitacion.delete()
        return redirect('inicio')  # Regresa al panel principal
    return render(request, 'eliminar_habitacion.html', {'habitacion': habitacion})


# 4. VER DETALLE DE HABITACIÓN
def detalle_habitacion(request, habitacion_id):
    habitacion = get_object_or_404(Habitat, id=habitacion_id)
    return render(request, 'detalle_habitacion.html', {'habitacion': habitacion})





