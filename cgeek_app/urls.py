from django.urls import path, include
from django.views.generic import TemplateView
from rest_framework.routers import DefaultRouter
from . import views
from . import api_views

router = DefaultRouter()
router.register(r'categorias', api_views.CategoriasEquipoViewSet)
router.register(r'clientes', api_views.ClientesViewSet)
router.register(r'equipos', api_views.EquiposViewSet)
router.register(r'estados', api_views.EstadosServicioViewSet)
router.register(r'orden_detalles', api_views.OrdenDetallesViewSet)
router.register(r'ordenes', api_views.OrdenesServicioViewSet)
router.register(r'roles', api_views.RolesViewSet)
router.register(r'servicios', api_views.ServiciosCatalogoViewSet)
router.register(r'usuarios', api_views.UsuariosViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('sw.js', TemplateView.as_view(template_name='cgeek_app/sw.js', content_type='application/javascript'), name='sw.js'),
    path('manifest.json', TemplateView.as_view(template_name='cgeek_app/manifest.json', content_type='application/json'), name='manifest.json'),
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('nueva_orden/', views.nueva_orden_view, name='nueva_orden'),
    path('editar_orden/<int:id_orden>/', views.editar_orden_view, name='editar_orden'),
    path('pdf_orden/<int:id_orden>/', views.generar_pdf_orden_view, name='generar_pdf_orden'),
]
