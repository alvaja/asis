from django.urls import path
from . import views

urlpatterns = [
    # Páginas principales
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Autenticación
    path('login_user/', views.user_login, name='login_user'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.register, name='register'),
    
    # Estudiantes
    path('estudiantes/', views.lista_estudiantes, name='lista_estudiantes'),
    path('estudiantes/crear_estudiante/', views.crear_estudiante, name='crear_estudiante'),
    path('estudiantes/editar/<int:pk>/', views.editar_estudiante, name='editar_estudiante'),
    path('estudiantes/eliminar/<int:pk>/', views.eliminar_estudiante, name='eliminar_estudiante'),
    path('estudiantes/cargar_estudiante/', views.cargar_estudiantes_json, name='cargar_estudiantes_json'),
    
    # Asistencia
    path('asistencia/registro/', views.registro_asistencia, name='registro_asistencia'),
    path('asistencia/guardar/', views.guardar_asistencia, name='guardar_asistencia'),
    path('asistencia/reporte_asistencia/', views.reporte_asistencia, name='reporte_asistencia'),
]