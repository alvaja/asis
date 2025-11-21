# asistencia/forms/maestro_form.py
from django import forms
from asistencia.models import Maestro


class MaestroForm(forms.ModelForm):
    class Meta:
        model = Maestro  # Asegúrate de haber importado el modelo Maestro
        fields = ['nombre', 'apellido']  # Ajusta los campos según tu modelo

        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
        }   
        help_texts = {
            'nombre': '',
            'apellido': '',
        }
        labels = {
            'nombre': 'Nombre',
            'apellido': 'Apellido',
        }
        error_messages = {
            'nombre': {
                'required': 'Este campo es requerido',
            },
            'apellido': {
                'required': 'Este campo es requerido',
            },
        }
        