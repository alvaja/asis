from django.db import models
from django.contrib.auth.models import User

class Colegio(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Colegio"
        verbose_name_plural = "Colegios"

class Grado(models.Model):
    nombre = models.CharField(max_length=20)  # Ejemplo: "6°"
    descripcion = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Grado"
        verbose_name_plural = "Grados"

class Curso(models.Model):
    grado = models.ForeignKey(Grado, on_delete=models.CASCADE)
    seccion = models.CharField(max_length=10)  # Ejemplo: "C" para 6°C
    anio_escolar = models.CharField(max_length=10)  # Ejemplo: "2025"

    def __str__(self):
        return f"{self.grado.nombre}{self.seccion} ({self.anio_escolar})"

    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"
        unique_together = ['grado', 'seccion', 'anio_escolar']

class Maestro(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='maestro')
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    email = models.EmailField(blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    colegio = models.ForeignKey(Colegio, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    class Meta:
        verbose_name = "Maestro"
        verbose_name_plural = "Maestros"

class Estudiante(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    fecha_nacimiento = models.DateField(blank=True, null=True)
    direccion = models.CharField(max_length=200, blank=True, null=True)
    telefono_contacto = models.CharField(max_length=20, blank=True, null=True)
    colegio = models.ForeignKey(Colegio, on_delete=models.CASCADE)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    class Meta:
        verbose_name = "Estudiante"
        verbose_name_plural = "Estudiantes"

class HoraClase(models.Model):
    numero_hora = models.IntegerField(unique=True)
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()

    def __str__(self):
        return f"Hora {self.numero_hora} ({self.hora_inicio.strftime('%H:%M')} - {self.hora_fin.strftime('%H:%M')})"

    class Meta:
        verbose_name = "Hora de Clase"
        verbose_name_plural = "Horas de Clase"

class Asistencia(models.Model):
    ESTADOS = (
        ('P', 'Presente'),
        ('A', 'Ausente'),
        ('T', 'Tardanza'),
        ('J', 'Justificado'),
    )
    
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    maestro = models.ForeignKey(Maestro, on_delete=models.CASCADE)
    fecha = models.DateField()
    hora = models.ForeignKey(HoraClase, on_delete=models.CASCADE)
    estado = models.CharField(max_length=1, choices=ESTADOS)
    observacion = models.CharField(max_length=200, blank=True, null=True, default="sin observaciones")
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Asistencia de {self.estudiante} - {self.fecha} - Hora {self.hora.numero_hora}"

    class Meta:
        verbose_name = "Asistencia"
        verbose_name_plural = "Asistencias"
        unique_together = ['estudiante', 'fecha', 'hora']