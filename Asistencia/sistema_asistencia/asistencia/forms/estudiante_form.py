from django import forms
from asistencia.models import Colegio, Estudiante, Grado, Curso

class EstudianteForm(forms.ModelForm):
    # Campo para seleccionar el grado

    grado = forms.ModelChoiceField(queryset=Grado.objects.all(), label="Grado")
    # Inicialmente el queryset de curso es vacío; se actualizará en __init__
    curso = forms.ModelChoiceField(queryset=Curso.objects.all(), label="Curso")
    colegio = forms.ModelChoiceField(queryset=Colegio.objects.all(), label="Colegio")
    
    class Meta:
        model = Estudiante
        fields = ['nombre', 'apellido', 'grado', 'curso']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Si se han enviado datos (por ejemplo, al enviar el formulario)
        if 'grado' in self.data:
            try:
                grado_id = int(self.data.get('grado'))
                self.fields['curso'].queryset = Curso.objects.filter(grado_id=grado_id).order_by('descripcion')
            except (ValueError, TypeError):
                self.fields['curso'].queryset = Curso.objects.none()
        # En caso de que estemos editando una instancia existente,
        # mostramos los cursos correspondientes al grado de la instancia.
        elif self.instance.pk and self.instance.grado:
            self.fields['curso'].queryset = Curso.objects.filter(grado=self.instance.grado).order_by('descripcion')
