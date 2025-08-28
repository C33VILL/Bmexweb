from django.urls import path
from . import views
from .views import (
    AreaListView, AreaDetailView, AreaCreateView, AreaUpdateView, AreaDeleteView,
    DepartamentoListView, DepartamentoDetailView, DepartamentoCreateView, DepartamentoUpdateView, DepartamentoDeleteView,
    UsuarioListView, UsuarioDetailView, UsuarioCreateView, UsuarioUpdateView, UsuarioDeleteView,
    DispositivoListView, DispositivoDetailView, DispositivoCreateView, DispositivoUpdateView, DispositivoDeleteView,
    ComputadoraLaptopListView, ComputadoraLaptopDetailView, ComputadoraLaptopCreateView, 
    ComputadoraLaptopUpdateView, ComputadoraLaptopDeleteView,
    DockingStationListView, DockingStationDetailView, DockingStationCreateView,
    DockingStationUpdateView, DockingStationDeleteView,
    MonitorListView, MonitorDetailView, MonitorCreateView, MonitorUpdateView, MonitorDeleteView,
    TelefonoListView, TelefonoDetailView, TelefonoCreateView, TelefonoUpdateView, TelefonoDeleteView,
    PerifericoListView, PerifericoDetailView, PerifericoCreateView, PerifericoUpdateView, PerifericoDeleteView,
    AsignacionListView, AsignacionDetailView, AsignacionCreateView, AsignacionUpdateView, AsignacionDeleteView,
    DashboardView
)

urlpatterns = [
    # Dashboard
    path('', DashboardView.as_view(), name='dashboard'),
    
    # Reportes
    path('reportes/por-departamento/', views.reporte_dispositivos_por_departamento, name='reporte_dispositivos_por_departamento'),
    path('reportes/exportar-excel/', views.exportar_reporte_excel, name='exportar_reporte_excel'),
    
    # Área URLs
    path('area/', AreaListView.as_view(), name='area_list'),
    path('area/<int:pk>/', AreaDetailView.as_view(), name='area_detail'),
    path('area/crear/', AreaCreateView.as_view(), name='area_create'),
    path('area/<int:pk>/editar/', AreaUpdateView.as_view(), name='area_update'),
    path('area/<int:pk>/eliminar/', AreaDeleteView.as_view(), name='area_delete'),
    
    # Departamento URLs
    path('departamento/', DepartamentoListView.as_view(), name='departamento_list'),
    path('departamento/<int:pk>/', DepartamentoDetailView.as_view(), name='departamento_detail'),
    path('departamento/crear/', DepartamentoCreateView.as_view(), name='departamento_create'),
    path('departamento/<int:pk>/editar/', DepartamentoUpdateView.as_view(), name='departamento_update'),
    path('departamento/<int:pk>/eliminar/', DepartamentoDeleteView.as_view(), name='departamento_delete'),
    
    # Usuario URLs
    path('usuario/', UsuarioListView.as_view(), name='usuario_list'),
    path('usuario/<int:pk>/', UsuarioDetailView.as_view(), name='usuario_detail'),
    path('usuario/crear/', UsuarioCreateView.as_view(), name='usuario_create'),
    path('usuario/<int:pk>/editar/', UsuarioUpdateView.as_view(), name='usuario_update'),
    path('usuario/<int:pk>/eliminar/', UsuarioDeleteView.as_view(), name='usuario_delete'),
    
    # Dispositivo URLs
    path('dispositivo/', DispositivoListView.as_view(), name='dispositivo_list'),
    path('dispositivo/<int:pk>/', DispositivoDetailView.as_view(), name='dispositivo_detail'),
    path('dispositivo/crear/', DispositivoCreateView.as_view(), name='dispositivo_create'),
    path('dispositivo/<int:pk>/editar/', DispositivoUpdateView.as_view(), name='dispositivo_update'),
    path('dispositivo/<int:pk>/eliminar/', DispositivoDeleteView.as_view(), name='dispositivo_delete'),
    
    # Computadora/Laptop URLs
    path('computadora/', ComputadoraLaptopListView.as_view(), name='computadora_list'),
    path('computadora/<int:pk>/', ComputadoraLaptopDetailView.as_view(), name='computadora_detail'),
    path('computadora/crear/', ComputadoraLaptopCreateView.as_view(), name='computadora_create'),
    path('computadora/<int:pk>/editar/', ComputadoraLaptopUpdateView.as_view(), name='computadora_update'),
    path('computadora/<int:pk>/eliminar/', ComputadoraLaptopDeleteView.as_view(), name='computadora_delete'),
    
    # Docking Station URLs
    path('docking/', DockingStationListView.as_view(), name='docking_list'),
    path('docking/<int:pk>/', DockingStationDetailView.as_view(), name='docking_detail'),
    path('docking/crear/', DockingStationCreateView.as_view(), name='docking_create'),
    path('docking/<int:pk>/editar/', DockingStationUpdateView.as_view(), name='docking_update'),
    path('docking/<int:pk>/eliminar/', DockingStationDeleteView.as_view(), name='docking_delete'),
    
    # Monitor URLs
    path('monitor/', MonitorListView.as_view(), name='monitor_list'),
    path('monitor/<int:pk>/', MonitorDetailView.as_view(), name='monitor_detail'),
    path('monitor/crear/', MonitorCreateView.as_view(), name='monitor_create'),
    path('monitor/<int:pk>/editar/', MonitorUpdateView.as_view(), name='monitor_update'),
    path('monitor/<int:pk>/eliminar/', MonitorDeleteView.as_view(), name='monitor_delete'),
    
    # Teléfono URLs
    path('telefono/', TelefonoListView.as_view(), name='telefono_list'),
    path('telefono/<int:pk>/', TelefonoDetailView.as_view(), name='telefono_detail'),
    path('telefono/crear/', TelefonoCreateView.as_view(), name='telefono_create'),
    path('telefono/<int:pk>/editar/', TelefonoUpdateView.as_view(), name='telefono_update'),
    path('telefono/<int:pk>/eliminar/', TelefonoDeleteView.as_view(), name='telefono_delete'),
    
    # Periférico URLs
    path('periferico/', PerifericoListView.as_view(), name='periferico_list'),
    path('periferico/<int:pk>/', PerifericoDetailView.as_view(), name='periferico_detail'),
    path('periferico/crear/', PerifericoCreateView.as_view(), name='periferico_create'),
    path('periferico/<int:pk>/editar/', PerifericoUpdateView.as_view(), name='periferico_update'),
    path('periferico/<int:pk>/eliminar/', PerifericoDeleteView.as_view(), name='periferico_delete'),
    
    # Asignación URLs
    path('asignacion/', AsignacionListView.as_view(), name='asignacion_list'),
    path('asignacion/<int:pk>/', AsignacionDetailView.as_view(), name='asignacion_detail'),
    path('asignacion/crear/', AsignacionCreateView.as_view(), name='asignacion_create'),
    path('asignacion/<int:pk>/editar/', AsignacionUpdateView.as_view(), name='asignacion_update'),
    path('asignacion/<int:pk>/eliminar/', AsignacionDeleteView.as_view(), name='asignacion_delete'),
]
