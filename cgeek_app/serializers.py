from rest_framework import serializers
from .models import (
    CategoriasEquipo, Clientes, Equipos, EstadosServicio,
    OrdenDetalles, OrdenesServicio, Roles, ServiciosCatalogo, Usuarios
)

class CategoriasEquipoSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriasEquipo
        fields = '__all__'

class ClientesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Clientes
        fields = '__all__'

class EquiposSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipos
        fields = '__all__'

class EstadosServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadosServicio
        fields = '__all__'

class OrdenDetallesSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrdenDetalles
        fields = '__all__'

class OrdenesServicioSerializer(serializers.ModelSerializer):
    # Opcionalmente, podemos agregar campos anidados si queremos que la orden 
    # traiga todos los datos del equipo y del cliente en una sola petición.
    # Por ahora lo dejamos básico.
    class Meta:
        model = OrdenesServicio
        fields = '__all__'

class RolesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Roles
        fields = '__all__'

class ServiciosCatalogoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiciosCatalogo
        fields = '__all__'

class UsuariosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuarios
        fields = ['id_usuario', 'nombre_usuario', 'nombre_completo', 'id_rol', 'fecha_creacion']
        # No incluimos el password por seguridad
