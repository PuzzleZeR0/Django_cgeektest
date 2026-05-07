from django.contrib import admin
from .models import Usuarios, Roles, CategoriasEquipo, Equipos, Clientes, OrdenesServicio, EstadosServicio

admin.site.register(Usuarios)
admin.site.register(Roles)
admin.site.register(CategoriasEquipo)
admin.site.register(Equipos)
admin.site.register(Clientes)
admin.site.register(EstadosServicio)

@admin.register(OrdenesServicio)
class OrdenesServicioAdmin(admin.ModelAdmin):
    list_display = ('id_orden', 'id_equipo', 'fecha_ingreso', 'id_estado')
    search_fields = ('falla_reportada',)
