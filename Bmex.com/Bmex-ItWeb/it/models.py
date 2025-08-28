from django.db import models

# Create your models here.

TIPO_DISPOSITIVO_CHOICES = [
    ('laptop', 'Laptop'),
    ('docking station', 'Docking Station'),
    ('monitor', 'Monitor'),
    ('telefono', 'Teléfono'),
    ('periferico', 'Periférico'),
    ('pc','pc'),
]

ESTADO_DISPOSITIVO_CHOICES = [
    ('in_use', 'En uso'),
    ('in_stock', 'En stock'),
    ('EOL', 'Fin de vida'),
    ('RFD','Ready For Delivery')
]

TIPO_COMPUTADORA_CHOICES = [
    ('PC', 'PC'),
    ('Laptop', 'Laptop'),
]

UBICACION_CHOICES = [
    ('oficina', 'Oficina'),
    ('home office', 'Home Office'),
]

class Area(models.Model):
    nombre_area = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nombre_area

class Departamento(models.Model):
    nombre_departamento = models.CharField(max_length=50, unique=True)
    area = models.ForeignKey(Area, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre_departamento

class Usuario(models.Model):
    nombre_completo = models.CharField(max_length=100)
    usuario_acceso = models.CharField(max_length=50, unique=True)
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre_completo

class Dispositivo(models.Model):
    tipo_dispositivo = models.CharField(max_length=20, choices=TIPO_DISPOSITIVO_CHOICES)
    marca = models.CharField(max_length=50, blank=True, null=True)
    modelo = models.CharField(max_length=50, blank=True, null=True)
    service_tag = models.CharField(max_length=50, unique=True, blank=True, null=True)
    numero_serie = models.CharField(max_length=50, unique=True, blank=True, null=True)
    fecha_compra = models.DateField(blank=True, null=True)
    fecha_inicio_garantia = models.DateField(blank=True, null=True)
    fecha_fin_garantia = models.DateField(blank=True, null=True)
    estado = models.CharField(max_length=20, choices=ESTADO_DISPOSITIVO_CHOICES)

    def __str__(self):
        return f"{self.tipo_dispositivo} - {self.marca} {self.modelo or ''}"

class ComputadoraLaptop(models.Model):
    dispositivo = models.OneToOneField(Dispositivo, on_delete=models.CASCADE, primary_key=True)
    nombre = models.CharField(max_length=50, unique=True)
    tipo = models.CharField(max_length=10, choices=TIPO_COMPUTADORA_CHOICES)
    CPU = models.CharField(max_length=100, blank=True, null=True)
    GPU = models.CharField(max_length=100, blank=True, null=True)
    RAM = models.CharField(max_length=20, blank=True, null=True)
    ROM = models.CharField(max_length=20, blank=True, null=True)

class DockingStation(models.Model):
    dispositivo = models.OneToOneField(Dispositivo, on_delete=models.CASCADE, primary_key=True)
    modelos_compatibles = models.TextField(blank=True, null=True)
    potencia_salida = models.CharField(max_length=20, blank=True, null=True)

class Monitor(models.Model):
    dispositivo = models.OneToOneField(Dispositivo, on_delete=models.CASCADE, primary_key=True)
    tamaño_pantalla = models.DecimalField(max_digits=4, decimal_places=1)
    resolucion = models.CharField(max_length=20, blank=True, null=True)

class Telefono(models.Model):
    dispositivo = models.OneToOneField(Dispositivo, on_delete=models.CASCADE, primary_key=True)
    IMEI = models.CharField(max_length=20, unique=True)
    numero_telefonico = models.CharField(max_length=15, unique=True, blank=True, null=True)

class Periferico(models.Model):
    tipo_periferico = models.CharField(max_length=50)
    marca = models.CharField(max_length=50, blank=True, null=True)
    modelo = models.CharField(max_length=50, blank=True, null=True)
    stock_actual = models.IntegerField()
    stock_minimo = models.IntegerField()

class Asignacion(models.Model):
    dispositivo = models.ForeignKey(Dispositivo, on_delete=models.CASCADE)
    usuario = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, related_name='asignaciones')
    fecha_asignacion = models.DateField()
    fecha_devolucion = models.DateField(blank=True, null=True)
    ubicacion = models.CharField(max_length=20, choices=UBICACION_CHOICES)





