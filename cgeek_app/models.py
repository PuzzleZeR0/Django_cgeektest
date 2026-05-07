# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class CategoriasEquipo(models.Model):
    id_categoria = models.AutoField(primary_key=True)
    nombre_categoria = models.CharField(unique=True, max_length=50)


class Clientes(models.Model):
    id_cliente = models.AutoField(primary_key=True)
    nombre_completo = models.CharField(max_length=100)
    email = models.CharField(unique=True, max_length=100, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    direccion = models.CharField(max_length=200, blank=True, null=True)


class Equipos(models.Model):
    id_equipo = models.AutoField(primary_key=True)
    id_cliente = models.ForeignKey(Clientes, models.DO_NOTHING, db_column='id_cliente')
    id_categoria = models.ForeignKey(CategoriasEquipo, models.DO_NOTHING, db_column='id_categoria')
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    numero_serie = models.CharField(unique=True, max_length=100, blank=True, null=True)


class EstadosServicio(models.Model):
    id_estado = models.AutoField(primary_key=True)
    descripcion = models.CharField(unique=True, max_length=50)


class OrdenDetalles(models.Model):
    id_detalle = models.AutoField(primary_key=True)
    id_orden = models.ForeignKey('OrdenesServicio', models.DO_NOTHING, db_column='id_orden')
    id_servicio = models.ForeignKey('ServiciosCatalogo', models.DO_NOTHING, db_column='id_servicio')
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    cantidad = models.IntegerField(blank=True, null=True)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)


class OrdenesServicio(models.Model):
    id_orden = models.AutoField(primary_key=True)
    id_equipo = models.ForeignKey(Equipos, models.DO_NOTHING, db_column='id_equipo')
    id_usuario_recepcion = models.ForeignKey('Usuarios', models.DO_NOTHING, db_column='id_usuario_recepcion')
    id_estado = models.ForeignKey(EstadosServicio, models.DO_NOTHING, db_column='id_estado')
    falla_reportada = models.TextField()
    diagnostico_tecnico = models.TextField(blank=True, null=True)
    fecha_ingreso = models.DateTimeField(blank=True, null=True)
    fecha_promesa = models.DateTimeField(blank=True, null=True)


class Roles(models.Model):
    id_rol = models.AutoField(primary_key=True)
    nombre_rol = models.CharField(unique=True, max_length=50)


class ServiciosCatalogo(models.Model):
    id_servicio = models.AutoField(primary_key=True)
    nombre_servicio = models.CharField(max_length=100)
    precio_actual = models.DecimalField(max_digits=10, decimal_places=2)


class Usuarios(models.Model):
    id_usuario = models.AutoField(primary_key=True)
    nombre_usuario = models.CharField(unique=True, max_length=50)
    password = models.CharField(max_length=255)
    nombre_completo = models.CharField(max_length=100)
    id_rol = models.ForeignKey(Roles, models.DO_NOTHING, db_column='id_rol')
    fecha_creacion = models.DateTimeField(blank=True, null=True)
