from django.contrib import admin
# Register your models here.


from .models import (
    Area,
    Departamento,
    Usuario,
    Dispositivo,
    ComputadoraLaptop,
    DockingStation,
    Monitor,
    Telefono,
    Periferico,
    Asignacion,
)

@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_area')
    search_fields = ('nombre_area',)

@admin.register(Departamento)
class DepartamentoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_departamento', 'area')
    list_filter = ('area',)
    search_fields = ('nombre_departamento',)

@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_completo', 'usuario_acceso', 'departamento')
    list_filter = ('departamento',)
    search_fields = ('nombre_completo', 'usuario_acceso')

@admin.register(Dispositivo)
class DispositivoAdmin(admin.ModelAdmin):
    list_display = ('id', 'tipo_dispositivo', 'marca', 'modelo', 'estado')
    list_filter = ('tipo_dispositivo', 'estado')
    search_fields = ('marca', 'modelo', 'service_tag', 'numero_serie')

@admin.register(ComputadoraLaptop)
class ComputadoraLaptopAdmin(admin.ModelAdmin):
    list_display = ('dispositivo', 'nombre', 'tipo', 'CPU', 'GPU', 'RAM', 'ROM')
    search_fields = ('nombre', 'CPU', 'GPU')

@admin.register(DockingStation)
class DockingStationAdmin(admin.ModelAdmin):
    list_display = ('dispositivo', 'potencia_salida')
    search_fields = ('modelos_compatibles',)

@admin.register(Monitor)
class MonitorAdmin(admin.ModelAdmin):
    list_display = ('dispositivo', 'tamaño_pantalla', 'resolucion')
    search_fields = ('resolucion',)

@admin.register(Telefono)
class TelefonoAdmin(admin.ModelAdmin):
    list_display = ('dispositivo', 'IMEI', 'numero_telefonico')
    search_fields = ('IMEI', 'numero_telefonico')

@admin.register(Periferico)
class PerifericoAdmin(admin.ModelAdmin):
    list_display = ('id', 'tipo_periferico', 'marca', 'modelo', 'stock_actual', 'stock_minimo')
    search_fields = ('tipo_periferico', 'marca', 'modelo')

@admin.register(Asignacion)
class AsignacionAdmin(admin.ModelAdmin):
    list_display = ('id', 'dispositivo', 'usuario', 'fecha_asignacion', 'fecha_devolucion', 'ubicacion')
    list_filter = ('ubicacion', 'fecha_asignacion', 'fecha_devolucion')
    search_fields = ('usuario__nombre_completo', 'dispositivo__service_tag')
