from django.contrib import admin
from .models import Colegio, Grado, Curso, Maestro, Estudiante, HoraClase, Asistencia

class ColegioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'direccion', 'telefono')
    search_fields = ('nombre',)

class GradoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')
    search_fields = ('nombre',)

class CursoAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'grado', 'seccion', 'anio_escolar')
    list_filter = ('grado', 'anio_escolar')
    search_fields = ('seccion', 'anio_escolar')

class MaestroAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'email', 'telefono', 'colegio')
    list_filter = ('colegio',)
    search_fields = ('nombre', 'apellido', 'email')

class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'curso', 'colegio')
    list_filter = ('curso', 'colegio')
    search_fields = ('nombre', 'apellido')

class HoraClaseAdmin(admin.ModelAdmin):
    list_display = ('numero_hora', 'hora_inicio', 'hora_fin')
    ordering = ('numero_hora',)

class AsistenciaAdmin(admin.ModelAdmin):
    list_display = ('estudiante', 'fecha', 'hora', 'estado', 'maestro')
    list_filter = ('fecha', 'estado', 'hora', 'maestro')
    search_fields = ('estudiante__nombre', 'estudiante__apellido', 'observacion')
    date_hierarchy = 'fecha'

# Registrar los modelos con sus configuraciones personalizadas
admin.site.register(Colegio, ColegioAdmin)
admin.site.register(Grado, GradoAdmin)
admin.site.register(Curso, CursoAdmin)
admin.site.register(Maestro, MaestroAdmin)
admin.site.register(Estudiante, EstudianteAdmin)
admin.site.register(HoraClase, HoraClaseAdmin)
admin.site.register(Asistencia, AsistenciaAdmin)