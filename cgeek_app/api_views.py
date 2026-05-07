from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import (
    CategoriasEquipo, Clientes, Equipos, EstadosServicio,
    OrdenDetalles, OrdenesServicio, Roles, ServiciosCatalogo, Usuarios
)
from .serializers import (
    CategoriasEquipoSerializer, ClientesSerializer, EquiposSerializer,
    EstadosServicioSerializer, OrdenDetallesSerializer, OrdenesServicioSerializer,
    RolesSerializer, ServiciosCatalogoSerializer, UsuariosSerializer
)

class CategoriasEquipoViewSet(viewsets.ModelViewSet):
    queryset = CategoriasEquipo.objects.all()
    serializer_class = CategoriasEquipoSerializer
    permission_classes = [AllowAny]

class ClientesViewSet(viewsets.ModelViewSet):
    queryset = Clientes.objects.all()
    serializer_class = ClientesSerializer
    permission_classes = [AllowAny]

class EquiposViewSet(viewsets.ModelViewSet):
    queryset = Equipos.objects.all()
    serializer_class = EquiposSerializer
    permission_classes = [AllowAny]

class EstadosServicioViewSet(viewsets.ModelViewSet):
    queryset = EstadosServicio.objects.all()
    serializer_class = EstadosServicioSerializer
    permission_classes = [AllowAny]

class OrdenDetallesViewSet(viewsets.ModelViewSet):
    queryset = OrdenDetalles.objects.all()
    serializer_class = OrdenDetallesSerializer
    permission_classes = [AllowAny]

class OrdenesServicioViewSet(viewsets.ModelViewSet):
    queryset = OrdenesServicio.objects.all()
    serializer_class = OrdenesServicioSerializer
    permission_classes = [AllowAny]

class RolesViewSet(viewsets.ModelViewSet):
    queryset = Roles.objects.all()
    serializer_class = RolesSerializer
    permission_classes = [AllowAny]

class ServiciosCatalogoViewSet(viewsets.ModelViewSet):
    queryset = ServiciosCatalogo.objects.all()
    serializer_class = ServiciosCatalogoSerializer
    permission_classes = [AllowAny]

class UsuariosViewSet(viewsets.ModelViewSet):
    queryset = Usuarios.objects.all()
    serializer_class = UsuariosSerializer
    permission_classes = [AllowAny]
