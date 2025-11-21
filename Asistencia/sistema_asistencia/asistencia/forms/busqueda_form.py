from django import forms
from asistencia.models import Grado, Curso
# Suponiendo que tengas un modelo o una forma de representar la hora (por ejemplo, HoraClase)
# Si no, puedes usar un ChoiceField o un ModelChoiceField con tus horas definidas.

class AsistenciaBusquedaForm(forms.Form):
    fecha = forms.DateField(label="Fecha", widget=forms.TextInput(attrs={'type': 'date'}))
    hora = forms.ChoiceField(label="Hora de clase", choices=[('0','Hora 0 (6:00 - 6:15)'),
                                                             ('1','Hora 1 (6:15 - 7:00)'),
                                                             ('2','Hora 2 (7:00 - 7:45)'),
                                                             ('3','Hora 3 (7:45 - 8:30)'),
                                                             ('4','Hora 4 (9:00 - 9:50)'),                                             ('5','Hora 5 (11:00 - 11:55)'),
                                                             ('5','Hora 5 (9:50 - 10:40)'),
                                                             ('6','Hora 6 (10:40 - 11:30)'),
                                                             ('7','Hora 7 (11:50 - 12:40)'),
                                                             ('8','Hora 8 (12:40 - 13:30)'),
                                                            ])
    curso = forms.ModelChoiceField(queryset=Curso.objects.all(), label="Curso", required=True)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Lógica para filtrar cursos según el grado seleccionado
        if 'grado' in self.data:
            try:
                grado_id = int(self.data.get('grado'))
                self.fields['curso'].queryset = Curso.objects.filter(grado_id=grado_id)
            except (ValueError, TypeError):
                self.fields['curso'].queryset = Curso.objects.none()
        # Si estamos editando o volviendo a cargar la página con un grado ya seleccionado
        elif self.initial.get('grado'):
            grado = self.initial.get('grado')
            self.fields['curso'].queryset = Curso.objects.filter(grado=grado).order_by('descripcion')
