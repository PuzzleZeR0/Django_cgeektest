import os
import django
import sys

# Configure django
sys.path.append('C:\\Users\\ivaan\\OneDrive\\Documentos\\Programacion\\AG\\P\\DjangoCGeek')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cgeek_config.settings')
django.setup()

from cgeek_app.models import Usuarios, Roles, CategoriasEquipo, EstadosServicio

# 1. Crear Roles Genericos
rol_admin, _ = Roles.objects.get_or_create(nombre_rol='Administrador')

# 2. Crear Usuario "admin" con "password"
Usuarios.objects.get_or_create(
    nombre_usuario='admin',
    defaults={
        'password': 'password',
        'nombre_completo': 'Ivan (Administrador)',
        'id_rol': rol_admin
    }
)

# 3. Crear Categorías Clave (Las mismas de tu base anterior)
cats = ['Celular', 'Computadora de Escritorio', 'Laptop', 'Tablet', 'Consola']
for i, cat in enumerate(cats, start=1):
    CategoriasEquipo.objects.get_or_create(id_categoria=i, defaults={'nombre_categoria': cat})

# 4. Crear Estados Base (Importantes para las etiquetas html)
estados = ['Recibido', 'En Diagnóstico', 'En Reparación', 'Listo para Entregar', 'Entregado']
for i, est in enumerate(estados, start=1):
    EstadosServicio.objects.get_or_create(id_estado=i, defaults={'descripcion': est})

print("¡Seed Completado! Usuarios y Categorias creados correctamente en SQLite.")
