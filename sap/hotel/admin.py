

# Register your models here.
from django.contrib import admin

from hotel.models import Habitat

from hotel.models import Cliente

from hotel.models import Reserva

admin.site.register(Habitat)
admin.site.register(Cliente)
admin.site.register(Reserva)