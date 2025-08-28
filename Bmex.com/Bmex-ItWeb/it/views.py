from django.shortcuts import render
from django.urls import reverse_lazy
from django.db.models import Count
from django.http import HttpResponse
import openpyxl
from openpyxl.styles import Font
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView,  TemplateView
from .models import (
    Area, Departamento, Usuario, Dispositivo,
    ComputadoraLaptop, DockingStation, Monitor, Telefono,
    Periferico, Asignacion
)

class DashboardView(TemplateView):
    template_name = "dashboard/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_areas'] = Area.objects.count()
        context['total_departamentos'] = Departamento.objects.count()
        context['total_usuarios'] = Usuario.objects.count()
        context['total_dispositivos'] = Dispositivo.objects.count()
        context['total_asignaciones'] = Asignacion.objects.count()
        return context


# ------------------------
# VISTA DE REPORTE POR DEPARTAMENTO
# ------------------------
def reporte_dispositivos_por_departamento(request):
    """
    Genera un reporte segmentado por departamento con el total de dispositivos asignados,
    más el gran total general.
    """
    # Obtener todos los departamentos ordenados por área
    departamentos = Departamento.objects.all().order_by('area__nombre_area', 'nombre_departamento')

    reporte = []
    gran_total = 0

    for departamento in departamentos:
        # Usuarios que pertenecen a este departamento
        usuarios_departamento = Usuario.objects.filter(departamento=departamento)

        # Dispositivos asignados a estos usuarios
        dispositivos_departamento = Dispositivo.objects.filter(
            asignacion__usuario__in=usuarios_departamento
        ).distinct()

        total_departamento = dispositivos_departamento.count()
        gran_total += total_departamento

        reporte.append({
            'departamento': departamento.nombre_departamento,
            'area': departamento.area.nombre_area,
            'total_items': total_departamento,
            'dispositivos': dispositivos_departamento
        })

    context = {
        'reporte': reporte,
        'gran_total': gran_total
    }
    return render(request, 'reportes/reporte_por_departamento.html', context)

        
# ------------------------
# EXPORTAR REPORTE A EXCEL
# ------------------------
def exportar_reporte_excel(request):
    """
    Exporta un reporte completo de dispositivos a un archivo Excel, con hojas separadas por tipo de dispositivo
    y segmentado por departamentos.
    """
    # Crear libro de Excel
    wb = openpyxl.Workbook()
    
    # Eliminar la hoja por defecto si no se va a usar
    if 'Sheet' in wb.sheetnames:
        del wb['Sheet']
    
    # Obtener todos los departamentos
    departamentos = Departamento.objects.all().order_by('area__nombre_area', 'nombre_departamento')
    
    # Tipos de dispositivos a incluir en el reporte
    tipos_dispositivo = ['laptop', 'pc', 'docking station', 'monitor', 'telefono']
    
    # Crear una hoja por cada tipo de dispositivo
    for tipo in tipos_dispositivo:
        # Crear la hoja para este tipo de dispositivo
        ws = wb.create_sheet(title=tipo.capitalize())
        
        # Encabezados generales
        ws.append(["Reporte de " + tipo.capitalize() + " por Departamento"])
        ws.append([])  # Línea en blanco
        
        # Diccionario para almacenar los totales por departamento
        totales_departamento = {}
        
        # Obtener todos los dispositivos de este tipo
        dispositivos = Dispositivo.objects.filter(tipo_dispositivo=tipo)
        
        # Procesar cada departamento
        for departamento in departamentos:
            # Obtener usuarios de este departamento
            usuarios_departamento = Usuario.objects.filter(departamento=departamento)
            
            # Obtener dispositivos asignados a estos usuarios
            dispositivos_departamento = dispositivos.filter(
                asignacion__usuario__in=usuarios_departamento
            ).distinct()
            
            # Si no hay dispositivos de este tipo en el departamento, saltar
            if not dispositivos_departamento.exists():
                continue
            
            # Agregar encabezado de departamento
            ws.append([f"Departamento: {departamento.nombre_departamento} (Área: {departamento.area.nombre_area})"])
            
            # Encabezados de tabla según el tipo de dispositivo
            if tipo in ['laptop', 'pc']:
                headers = ["Service Tag", "Marca", "Modelo", "Tipo", "CPU", "RAM", "Usuario Asignado", "Estado"]
            elif tipo == 'docking station':
                headers = ["Service Tag", "Marca", "Modelo", "Modelos Compatibles", "Usuario Asignado", "Estado"]
            elif tipo == 'monitor':
                headers = ["Service Tag", "Marca", "Modelo", "Tamaño Pantalla", "Resolución", "Usuario Asignado", "Estado"]
            elif tipo == 'telefono':
                headers = ["IMEI", "Marca", "Modelo", "Número Telefónico", "Usuario Asignado", "Estado"]
            
            ws.append(headers)
            
            # Aplicar negrita a los encabezados
            for cell in ws[ws.max_row]:
                cell.font = Font(bold=True)
            
            # Agregar filas con los dispositivos
            for dispositivo in dispositivos_departamento:
                # Obtener la asignación activa (si existe)
                asignacion = Asignacion.objects.filter(
                    dispositivo=dispositivo, 
                    fecha_devolucion__isnull=True
                ).first()
                
                usuario_asignado = asignacion.usuario.nombre_completo if asignacion and asignacion.usuario else "No asignado"
                
                # Datos comunes a todos los dispositivos
                row_data = [
                    dispositivo.service_tag or dispositivo.numero_serie or "-",
                    dispositivo.marca or "-",
                    dispositivo.modelo or "-"
                ]
                
                # Datos específicos por tipo
                if tipo in ['laptop', 'pc']:
                    try:
                        computadora = dispositivo.computadoralaptop
                        row_data.extend([
                            computadora.tipo,
                            computadora.CPU or "-",
                            computadora.RAM or "-",
                            usuario_asignado,
                            dispositivo.estado
                        ])
                    except ComputadoraLaptop.DoesNotExist:
                        row_data.extend(["-", "-", "-", usuario_asignado, dispositivo.estado])
                
                elif tipo == 'docking station':
                    try:
                        docking = dispositivo.dockingstation
                        row_data.extend([
                            docking.modelos_compatibles or "-",
                            usuario_asignado,
                            dispositivo.estado
                        ])
                    except DockingStation.DoesNotExist:
                        row_data.extend(["-", usuario_asignado, dispositivo.estado])
                
                elif tipo == 'monitor':
                    try:
                        monitor = dispositivo.monitor
                        row_data.extend([
                            f"{monitor.tamaño_pantalla}\"",
                            monitor.resolucion or "-",
                            usuario_asignado,
                            dispositivo.estado
                        ])
                    except Monitor.DoesNotExist:
                        row_data.extend(["-", "-", usuario_asignado, dispositivo.estado])
                
                elif tipo == 'telefono':
                    try:
                        telefono = dispositivo.telefono
                        row_data.extend([
                            telefono.IMEI or "-",
                            telefono.numero_telefonico or "-",
                            usuario_asignado,
                            dispositivo.estado
                        ])
                    except Telefono.DoesNotExist:
                        row_data.extend(["-", "-", usuario_asignado, dispositivo.estado])
                
                ws.append(row_data)
            
            # Calcular total para este departamento
            total_departamento = dispositivos_departamento.count()
            totales_departamento[departamento.nombre_departamento] = total_departamento
            
            # Agregar total del departamento
            ws.append(["Total " + departamento.nombre_departamento + ":", total_departamento])
            for cell in ws[ws.max_row][:2]:
                cell.font = Font(bold=True)
            
            ws.append([])  # Línea en blanco entre departamentos
        
        # Agregar total general si hay datos
        if totales_departamento:
            ws.append(["TOTAL GENERAL", sum(totales_departamento.values())])
            for cell in ws[ws.max_row][:2]:
                cell.font = Font(bold=True)
    
    # Hoja de resumen
    ws_resumen = wb.create_sheet(title="Resumen")
    ws_resumen.append(["Resumen de Dispositivos por Departamento"])
    ws_resumen.append([])
    
    # Encabezados de la hoja de resumen
    headers = ["Departamento", "Área"] + [tipo.capitalize() for tipo in tipos_dispositivo] + ["Total"]
    ws_resumen.append(headers)
    for cell in ws_resumen[ws_resumen.max_row]:
        cell.font = Font(bold=True)
    
    # Diccionario para almacenar totales por área
    totales_area = {}
    
    # Procesar cada departamento para el resumen
    for departamento in departamentos:
        row_data = [departamento.nombre_departamento, departamento.area.nombre_area]
        total_departamento = 0
        
        # Contar dispositivos por tipo en este departamento
        for tipo in tipos_dispositivo:
            usuarios_departamento = Usuario.objects.filter(departamento=departamento)
            count = Dispositivo.objects.filter(
                tipo_dispositivo=tipo,
                asignacion__usuario__in=usuarios_departamento
            ).distinct().count()
            
            row_data.append(count)
            total_departamento += count
        
        row_data.append(total_departamento)
        ws_resumen.append(row_data)
        
        # Acumular totales por área
        if departamento.area.nombre_area not in totales_area:
            totales_area[departamento.area.nombre_area] = {tipo: 0 for tipo in tipos_dispositivo}
            totales_area[departamento.area.nombre_area]['Total'] = 0
        
        for i, tipo in enumerate(tipos_dispositivo, start=2):
            totales_area[departamento.area.nombre_area][tipo] += row_data[i+1]
        totales_area[departamento.area.nombre_area]['Total'] += total_departamento
    
    # Totales por área
    ws_resumen.append([])
    for area, datos in totales_area.items():
        row_data = [f"Total {area}", area]
        for tipo in tipos_dispositivo:
            row_data.append(datos[tipo])
        row_data.append(datos['Total'])
        ws_resumen.append(row_data)
        for cell in ws_resumen[ws_resumen.max_row]:
            cell.font = Font(bold=True)
    
    # Gran total
    gran_total = sum([area_data['Total'] for area_data in totales_area.values()])
    ws_resumen.append([])
    ws_resumen.append(["GRAN TOTAL", ""] + [""] * len(tipos_dispositivo) + [gran_total])
    for cell in ws_resumen[ws_resumen.max_row]:
        cell.font = Font(bold=True)
    
    # Ajustar anchos de columnas (aproximado)
    for sheet in wb.sheetnames:
        ws = wb[sheet]
        if sheet == "Resumen":
            for col in range(1, len(headers) + 1):
                ws.column_dimensions[openpyxl.utils.get_column_letter(col)].width = 20
        else:
            for col in range(1, 10):
                ws.column_dimensions[openpyxl.utils.get_column_letter(col)].width = 20
    
    # Preparar respuesta HTTP
    response = HttpResponse(content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response['Content-Disposition'] = 'attachment; filename="reporte_completo_dispositivos.xlsx"'
    wb.save(response)
    return response



# ------------------------
# AREA
# ------------------------
class AreaListView(ListView):
    model = Area
    template_name = 'area/list.html'

class AreaDetailView(DetailView):
    model = Area
    template_name = 'area/detail.html'

class AreaCreateView(CreateView):
    model = Area
    fields = ['nombre_area']
    template_name = 'area/form.html'
    success_url = reverse_lazy('area_list')

class AreaUpdateView(UpdateView):
    model = Area
    fields = ['nombre_area']
    template_name = 'area/form.html'
    success_url = reverse_lazy('area_list')

class AreaDeleteView(DeleteView):
    model = Area
    template_name = 'area/confirm_delete.html'
    success_url = reverse_lazy('area_list')

# ------------------------
# DEPARTAMENTO
# ------------------------
class DepartamentoListView(ListView):
    model = Departamento
    template_name = 'departamento/list.html'

class DepartamentoDetailView(DetailView):
    model = Departamento
    template_name = 'departamento/detail.html'

class DepartamentoCreateView(CreateView):
    model = Departamento
    fields = ['nombre_departamento', 'area']
    template_name = 'departamento/form.html'
    success_url = reverse_lazy('departamento_list')

class DepartamentoUpdateView(UpdateView):
    model = Departamento
    fields = ['nombre_departamento', 'area']
    template_name = 'departamento/form.html'
    success_url = reverse_lazy('departamento_list')

class DepartamentoDeleteView(DeleteView):
    model = Departamento
    template_name = 'departamento/confirm_delete.html'
    success_url = reverse_lazy('departamento_list')

# ------------------------
# USUARIO
# ------------------------
class UsuarioListView(ListView):
    model = Usuario
    template_name = 'usuario/list.html'

class UsuarioDetailView(DetailView):
    model = Usuario
    template_name = 'usuario/detail.html'

class UsuarioCreateView(CreateView):
    model = Usuario
    fields = ['nombre_completo', 'usuario_acceso', 'departamento']
    template_name = 'usuario/form.html'
    success_url = reverse_lazy('usuario_list')

class UsuarioUpdateView(UpdateView):
    model = Usuario
    fields = ['nombre_completo', 'usuario_acceso', 'departamento']
    template_name = 'usuario/form.html'
    success_url = reverse_lazy('usuario_list')

class UsuarioDeleteView(DeleteView):
    model = Usuario
    template_name = 'usuario/confirm_delete.html'
    success_url = reverse_lazy('usuario_list')

# ------------------------
# DISPOSITIVO
# ------------------------
class DispositivoListView(ListView):
    model = Dispositivo
    template_name = 'dispositivo/list.html'

class DispositivoDetailView(DetailView):
    model = Dispositivo
    template_name = 'dispositivo/detail.html'

class DispositivoCreateView(CreateView):
    model = Dispositivo
    fields = [
        'tipo_dispositivo', 'marca', 'modelo', 'service_tag', 'numero_serie',
        'fecha_compra', 'fecha_inicio_garantia', 'fecha_fin_garantia', 'estado'
    ]
    template_name = 'dispositivo/form.html'
    success_url = reverse_lazy('dispositivo_list')

class DispositivoUpdateView(UpdateView):
    model = Dispositivo
    fields = [
        'tipo_dispositivo', 'marca', 'modelo', 'service_tag', 'numero_serie',
        'fecha_compra', 'fecha_inicio_garantia', 'fecha_fin_garantia', 'estado'
    ]
    template_name = 'dispositivo/form.html'
    success_url = reverse_lazy('dispositivo_list')

class DispositivoDeleteView(DeleteView):
    model = Dispositivo
    template_name = 'dispositivo/confirm_delete.html'
    success_url = reverse_lazy('dispositivo_list')

# ------------------------
# COMPUTADORA/LAPTOP
# ------------------------
class ComputadoraLaptopListView(ListView):
    model = ComputadoraLaptop
    template_name = 'computadora/list.html'

class ComputadoraLaptopDetailView(DetailView):
    model = ComputadoraLaptop
    template_name = 'computadora/detail.html'

class ComputadoraLaptopCreateView(CreateView):
    model = ComputadoraLaptop
    fields = ['dispositivo', 'nombre', 'tipo', 'CPU', 'GPU', 'RAM', 'ROM']
    template_name = 'computadora/form.html'
    success_url = reverse_lazy('computadora_list')

class ComputadoraLaptopUpdateView(UpdateView):
    model = ComputadoraLaptop
    fields = ['dispositivo', 'nombre', 'tipo', 'CPU', 'GPU', 'RAM', 'ROM']
    template_name = 'computadora/form.html'
    success_url = reverse_lazy('computadora_list')

class ComputadoraLaptopDeleteView(DeleteView):
    model = ComputadoraLaptop
    template_name = 'computadora/confirm_delete.html'
    success_url = reverse_lazy('computadora_list')

# ------------------------
# DOCKING STATION
# ------------------------
class DockingStationListView(ListView):
    model = DockingStation
    template_name = 'docking/list.html'

class DockingStationDetailView(DetailView):
    model = DockingStation
    template_name = 'docking/detail.html'

class DockingStationCreateView(CreateView):
    model = DockingStation
    fields = ['dispositivo', 'modelos_compatibles', 'potencia_salida']
    template_name = 'docking/form.html'
    success_url = reverse_lazy('docking_list')

class DockingStationUpdateView(UpdateView):
    model = DockingStation
    fields = ['dispositivo', 'modelos_compatibles', 'potencia_salida']
    template_name = 'docking/form.html'
    success_url = reverse_lazy('docking_list')

class DockingStationDeleteView(DeleteView):
    model = DockingStation
    template_name = 'docking/confirm_delete.html'
    success_url = reverse_lazy('docking_list')

# ------------------------
# MONITOR
# ------------------------
class MonitorListView(ListView):
    model = Monitor
    template_name = 'monitor/list.html'

class MonitorDetailView(DetailView):
    model = Monitor
    template_name = 'monitor/detail.html'

class MonitorCreateView(CreateView):
    model = Monitor
    fields = ['dispositivo', 'tamaño_pantalla', 'resolucion']
    template_name = 'monitor/form.html'
    success_url = reverse_lazy('monitor_list')

class MonitorUpdateView(UpdateView):
    model = Monitor
    fields = ['dispositivo', 'tamaño_pantalla', 'resolucion']
    template_name = 'monitor/form.html'
    success_url = reverse_lazy('monitor_list')

class MonitorDeleteView(DeleteView):
    model = Monitor
    template_name = 'monitor/confirm_delete.html'
    success_url = reverse_lazy('monitor_list')

# ------------------------
# TELEFONO
# ------------------------
class TelefonoListView(ListView):
    model = Telefono
    template_name = 'telefono/list.html'

class TelefonoDetailView(DetailView):
    model = Telefono
    template_name = 'telefono/detail.html'

class TelefonoCreateView(CreateView):
    model = Telefono
    fields = ['dispositivo', 'IMEI', 'numero_telefonico']
    template_name = 'telefono/form.html'
    success_url = reverse_lazy('telefono_list')

class TelefonoUpdateView(UpdateView):
    model = Telefono
    fields = ['dispositivo', 'IMEI', 'numero_telefonico']
    template_name = 'telefono/form.html'
    success_url = reverse_lazy('telefono_list')

class TelefonoDeleteView(DeleteView):
    model = Telefono
    template_name = 'telefono/confirm_delete.html'
    success_url = reverse_lazy('telefono_list')

# ------------------------
# PERIFERICO
# ------------------------
class PerifericoListView(ListView):
    model = Periferico
    template_name = 'periferico/list.html'

class PerifericoDetailView(DetailView):
    model = Periferico
    template_name = 'periferico/detail.html'

class PerifericoCreateView(CreateView):
    model = Periferico
    fields = ['tipo_periferico', 'marca', 'modelo', 'stock_actual', 'stock_minimo']
    template_name = 'periferico/form.html'
    success_url = reverse_lazy('periferico_list')

class PerifericoUpdateView(UpdateView):
    model = Periferico
    fields = ['tipo_periferico', 'marca', 'modelo', 'stock_actual', 'stock_minimo']
    template_name = 'periferico/form.html'
    success_url = reverse_lazy('periferico_list')

class PerifericoDeleteView(DeleteView):
    model = Periferico
    template_name = 'periferico/confirm_delete.html'
    success_url = reverse_lazy('periferico_list')

# ------------------------
# ASIGNACION
# ------------------------
class AsignacionListView(ListView):
    model = Asignacion
    template_name = 'asignacion/list.html'

class AsignacionDetailView(DetailView):
    model = Asignacion
    template_name = 'asignacion/detail.html'

class AsignacionCreateView(CreateView):
    model = Asignacion
    fields = ['dispositivo', 'usuario', 'fecha_asignacion', 'fecha_devolucion', 'ubicacion']
    template_name = 'asignacion/form.html'
    success_url = reverse_lazy('asignacion_list')

class AsignacionUpdateView(UpdateView):
    model = Asignacion
    fields = ['dispositivo', 'usuario', 'fecha_asignacion', 'fecha_devolucion', 'ubicacion']
    template_name = 'asignacion/form.html'
    success_url = reverse_lazy('asignacion_list')

class AsignacionDeleteView(DeleteView):
    model = Asignacion
    template_name = 'asignacion/confirm_delete.html'
    success_url = reverse_lazy('asignacion_list')

