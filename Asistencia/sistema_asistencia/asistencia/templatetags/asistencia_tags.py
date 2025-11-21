from django import template
from datetime import datetime, timedelta
from ..models import Asistencia

register = template.Library()

@register.filter
def get_estado_display(value):
    """Convierte el código de estado en una representación legible"""
    estados = {
        'P': 'Presente',
        'A': 'Ausente',
        'T': 'Tardanza',
        'J': 'Justificado'
    }
    return estados.get(value, value)

@register.filter
def get_estado_class(value):
    """Devuelve una clase CSS basada en el estado de asistencia"""
    clases = {
        'P': 'text-success',
        'A': 'text-danger',
        'T': 'text-warning',
        'J': 'text-info'
    }
    return clases.get(value, '')

@register.filter
def get_item(dictionary, key):
    """Obtiene un elemento de un diccionario por clave"""
    return dictionary.get(str(key), '')

@register.simple_tag
def get_asistencia_estudiante(estudiante_id, fecha, hora_id):
    """Obtiene el estado de asistencia para un estudiante en fecha y hora específicas"""
    try:
        asistencia = Asistencia.objects.get(
            estudiante_id=estudiante_id,
            fecha=fecha,
            hora_id=hora_id
        )
        return asistencia.estado
    except Asistencia.DoesNotExist:
        return ''

@register.simple_tag
def get_resumen_estudiante(estudiante_id, dias=30):
    """Obtiene un resumen de asistencia para un estudiante en los últimos días"""
    fecha_inicio = datetime.now().date() - timedelta(days=dias)
    
    asistencias = Asistencia.objects.filter(
        estudiante_id=estudiante_id,
        fecha__gte=fecha_inicio
    )
    
    total = asistencias.count()
    if total == 0:
        return {
            'total': 0,
            'presentes': 0,
            'ausentes': 0,
            'tardanzas': 0,
            'justificados': 0,
            'porcentaje_asistencia': 0
        }
    
    presentes = asistencias.filter(estado='P').count()
    ausentes = asistencias.filter(estado='A').count()
    tardanzas = asistencias.filter(estado='T').count()
    justificados = asistencias.filter(estado='J').count()
    
    # Considerar presentes y justificados como asistencia positiva
    porcentaje_asistencia = ((presentes + justificados) / total) * 100
    
    return {
        'total': total,
        'presentes': presentes,
        'ausentes': ausentes,
        'tardanzas': tardanzas,
        'justificados': justificados,
        'porcentaje_asistencia': round(porcentaje_asistencia, 1)
    }