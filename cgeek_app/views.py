from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from .models import Usuarios

def login_view(request):
    if request.method == 'POST':
        usuario = request.POST.get('usuario')
        contrasena = request.POST.get('password')
        try:
            user = Usuarios.objects.get(nombre_usuario=usuario, password=contrasena) # En texto plano como en Streamlit
            request.session['usuario_id'] = user.id_usuario
            request.session['usuario_nombre'] = user.nombre_usuario
            return redirect('dashboard')
        except Usuarios.DoesNotExist:
            messages.error(request, 'Credenciales incorrectas')
    
    return render(request, 'cgeek_app/login.html')

from .models import CategoriasEquipo, Clientes, Equipos, OrdenesServicio, EstadosServicio

def get_ordenes():
    ordenes_qs = OrdenesServicio.objects.select_related(
        'id_equipo__id_cliente', 
        'id_estado', 
        'id_usuario_recepcion'
    ).order_by('-fecha_ingreso')
    
    resultados = []
    for o in ordenes_qs:
        fecha_str = "N/A"
        if o.fecha_ingreso:
            fecha_str = o.fecha_ingreso.strftime("%d %b %Y")
            
        resultados.append({
            'id_orden': o.id_orden,
            'fecha_formateada': fecha_str,
            'cliente': o.id_equipo.id_cliente.nombre_completo if o.id_equipo and o.id_equipo.id_cliente else 'Desconocido',
            'email': o.id_equipo.id_cliente.email if o.id_equipo and o.id_equipo.id_cliente else '',
            'marca': o.id_equipo.marca if o.id_equipo else '',
            'modelo': o.id_equipo.modelo if o.id_equipo else '',
            'estado': o.id_estado.descripcion if o.id_estado else 'N/A',
            'recepcionista': o.id_usuario_recepcion.nombre_usuario if o.id_usuario_recepcion else 'N/A'
        })
    return resultados

def dashboard_view(request):
    if 'usuario_id' not in request.session:
        return redirect('login')
        
    ordenes = get_ordenes()
    reparando = sum(1 for o in ordenes if "REPARACI" in o['estado'].upper() or "DIAGN" in o['estado'].upper())
        
    return render(request, 'cgeek_app/dashboard.html', {
        'usuario': request.session.get('usuario_nombre'),
        'ordenes': ordenes,
        'reparando': reparando,
        'total_ordenes': len(ordenes)
    })

from django.utils import timezone

def nueva_orden_view(request):
    if 'usuario_id' not in request.session:
        return redirect('login')
        
    if request.method == 'POST':
        nombre = request.POST.get('cliente_nombre')
        email = request.POST.get('cliente_email')
        telefono = request.POST.get('cliente_telefono', '')
        
        id_categoria = request.POST.get('equipo_categoria')
        marca = request.POST.get('equipo_marca')
        modelo = request.POST.get('equipo_modelo', '')
        serie = request.POST.get('equipo_serie', '')
        
        falla = request.POST.get('orden_falla')
        
        # 1. Crear Cliente
        # Usamos objetos generados por django, sin usar .create para la BD no autogestionada si fallara, pero .save() funciona
        cliente = Clientes(nombre_completo=nombre, email=email, telefono=telefono)
        cliente.save()
        
        # 2. Crear Equipo
        equipo = Equipos(id_cliente=cliente, id_categoria_id=id_categoria, marca=marca, modelo=modelo, numero_serie=serie)
        equipo.save()
        
        # 3. Crear Orden
        orden = OrdenesServicio(id_equipo=equipo, id_usuario_recepcion_id=request.session['usuario_id'], id_estado_id=1, falla_reportada=falla, fecha_ingreso=timezone.now())
        orden.save()
        
        return redirect('/dashboard/?success=Orden+registrada+correctamente')
        
    categorias = CategoriasEquipo.objects.all()
    return render(request, 'cgeek_app/nueva_orden.html', {'categorias': categorias})

def editar_orden_view(request, id_orden):
    if 'usuario_id' not in request.session:
        return redirect('login')
        
    try:
        orden = OrdenesServicio.objects.select_related('id_equipo__id_cliente', 'id_estado').get(pk=id_orden)
    except OrdenesServicio.DoesNotExist:
        return redirect('dashboard')
        
    if request.method == 'POST':
        orden.falla_reportada = request.POST.get('orden_falla', orden.falla_reportada)
        orden.diagnostico_tecnico = request.POST.get('diagnostico_tecnico', orden.diagnostico_tecnico)
        
        id_estado = request.POST.get('orden_estado')
        if id_estado:
            orden.id_estado_id = int(id_estado)
            
        orden.save()
        return redirect('/dashboard/?success=Orden+actualizada')
        
    estados = EstadosServicio.objects.all()
    return render(request, 'cgeek_app/editar_orden.html', {
        'orden': orden,
        'estados': estados
    })

def generar_pdf_orden_view(request, id_orden):
    if 'usuario_id' not in request.session:
        return redirect('login')
        
    try:
        orden = OrdenesServicio.objects.select_related('id_equipo__id_cliente', 'id_estado', 'id_usuario_recepcion').get(pk=id_orden)
    except OrdenesServicio.DoesNotExist:
        return redirect('dashboard')
        
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="Ticket_Orden_{id_orden}.pdf"'
    
    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter
    
    # Header
    p.setFont("Helvetica-Bold", 20)
    p.drawString(50, height - 70, "SERVICIOS CGEEK - ORDEN DE TRABAJO")
    
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, height - 110, f"No. Orden: #{orden.id_orden}")
    p.setFont("Helvetica", 12)
    p.drawString(50, height - 130, f"Fecha Ingreso: {orden.fecha_ingreso.strftime('%d/%m/%Y') if orden.fecha_ingreso else 'N/A'}")
    p.drawString(50, height - 150, f"Recepcionista: {orden.id_usuario_recepcion.nombre_completo if orden.id_usuario_recepcion else 'N/A'}")
    
    # Estado Highlight
    p.setFont("Helvetica-Bold", 14)
    p.drawString(400, height - 110, f"Estado: {orden.id_estado.descripcion}")
    
    # Separator
    p.line(50, height - 170, width - 50, height - 170)
    
    # Cliente
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, height - 200, "DATOS DEL CLIENTE")
    p.setFont("Helvetica", 12)
    cliente = orden.id_equipo.id_cliente
    p.drawString(50, height - 225, f"Nombre Completo: {cliente.nombre_completo}")
    p.drawString(50, height - 245, f"Telefono: {cliente.telefono if cliente.telefono else 'No registrado'}")
    p.drawString(50, height - 265, f"Email: {cliente.email if cliente.email else 'No registrado'}")
    
    # Equipo
    p.setFont("Helvetica-Bold", 14)
    p.drawString(350, height - 200, "DATOS DEL EQUIPO")
    p.setFont("Helvetica", 12)
    equipo = orden.id_equipo
    p.drawString(350, height - 225, f"Marca/Modelo: {equipo.marca} {equipo.modelo}")
    p.drawString(350, height - 245, f"No. Serie: {equipo.numero_serie if equipo.numero_serie else 'No registrado'}")

    p.line(50, height - 290, width - 50, height - 290)
    
    # Diagnostico y Falla
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, height - 330, "FALLA REPORTADA:")
    p.setFont("Helvetica", 12)
    
    textobject = p.beginText(50, height - 355)
    textobject.setFont("Helvetica", 12)
    lines = orden.falla_reportada.split('\n')
    for line in lines:
        textobject.textLine(line.strip()[:80])
    p.drawText(textobject)
    
    # Diagnostico
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, height - 440, "DIAGNOSTICO TECNICO:")
    p.setFont("Helvetica", 12)
    
    textobject2 = p.beginText(50, height - 465)
    if orden.diagnostico_tecnico:
        for line in orden.diagnostico_tecnico.split('\n'):
            textobject2.textLine(line.strip()[:80])
    else:
        textobject2.textLine("Aun no se ha registrado un diagnostico tecnico para este equipo.")
    p.drawText(textobject2)
    
    # Footer firmas
    p.line(50, 200, width - 50, 200)
    p.setFont("Helvetica", 10)
    
    p.drawString(100, 150, "_________________________")
    p.drawString(120, 135, "Firma del Cliente")
    
    p.drawString(400, 150, "_________________________")
    p.drawString(410, 135, "Firma del Tecnico")
    
    p.setFont("Helvetica-Oblique", 9)
    p.drawString(50, 50, "Gracias por confiar en Servicios CGeek. Este documento sirve como comprobante de entrega y recepcion.")
    
    p.showPage()
    p.save()
    
    return response
