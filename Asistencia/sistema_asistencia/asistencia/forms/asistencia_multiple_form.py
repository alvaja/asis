from django import forms
from asistencia.models import Asistencia

class AsistenciaMultipleForm(forms.ModelForm):
    class Meta:
        model = Asistencia
        fields = ['estudiante', 'maestro', 'fecha', 'hora', 'estado']
