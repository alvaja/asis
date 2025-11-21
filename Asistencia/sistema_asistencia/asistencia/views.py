from itertools import count
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from datetime import date, datetime, timedelta
import json
from asistencia.forms import UserRegistrationForm
from asistencia.forms import EstudianteForm
from asistencia.forms import LoginForm
from  .models import Asistencia, Estudiante, Grado, Curso, Colegio, HoraClase, Maestro
from asistencia.forms import EstudianteForm
from asistencia.forms import LoginForm 
from asistencia.forms.busqueda_form import AsistenciaBusquedaForm





# Vista para la página de inicio
@login_required
def home(request):
    if request.user.is_authenticated:
        # Totales generales
        total_estudiantes = Estudiante.objects.count()
        total_maestros = Maestro.objects.count()
        total_asistencias = Asistencia.objects.count()
        
        # Estadísticas de asistencia de los últimos 7 días
        fecha_inicio = datetime.now().date() - timedelta(days=7)
        asistencias_semana = Asistencia.objects.filter(fecha__gte=fecha_inicio)
        
        hoy = date.today()
        asistencias_hoy = Asistencia.objects.filter(fecha=hoy)
        total_asistencias_hoy = asistencias_hoy.count()
        presentes = asistencias_hoy.filter(estado='P').count()
        ausentes = asistencias_hoy.filter(estado='A').count()
        tardanzas = asistencias_hoy.filter(estado='T').count()
        justificados = asistencias_hoy.filter(estado='J').count()

        dias = []
        asistencia_diaria = []


        dias_es = {
            'Monday': 'Lunes',
            'Tuesday': 'Martes',
            'Wednesday': 'Miércoles',
            'Thursday': 'Jueves',
            'Friday': 'Viernes',
            'Saturday': 'Sábado',
            'Sunday': 'Domingo'
        }

        # Cálculo diario (para el día de hoy)
        today = date.today()

        for i in range(8):
            current_day = today - timedelta(days=4 - i)
            # Obtener el nombre del día traducido
            day_name = current_day.strftime("%A")
            dias.append(dias_es.get(day_name, day_name))
            
            # Filtrar las asistencias para ese día con estado 'P' (Presente)
            present_count = Asistencia.objects.filter(fecha=current_day, estado='P').count()
            
            # Puedes calcular el porcentaje de asistencia (si total_estudiantes > 0)
            if total_estudiantes > 0:
                porcentaje = round((present_count / total_estudiantes) * 100, 1)
            else:
                porcentaje = 0
            
            asistencia_diaria.append(porcentaje)

        asistencias_hoy = Asistencia.objects.filter(fecha=today)
        total_asistencias_hoy = asistencias_hoy.count()
        ausentes_hoy = asistencias_hoy.filter(estado='A').count()

        # Actividad reciente (últimos 5 registros)
        actividad_reciente = Asistencia.objects.select_related('estudiante', 'maestro').filter(fecha=date.today()).order_by('-fecha')

        presentes_hoy = Asistencia.objects.filter(fecha=today, estado='P').count()

        if total_estudiantes > 0:
            porcentaje_diaria = round((presentes_hoy / total_estudiantes) * 100,2)
        else:
            porcentaje_diaria = 0

    # Armado del contexto para la plantilla
    context = {
        'app_name': 'Sistema de Asistencia Escolar',
        'total_estudiantes': total_estudiantes,
        'total_maestros': total_maestros,
        'total_asistencias': total_asistencias,
        # Estadísticas semanales
        'presentes': presentes,
        'ausentes': ausentes,
        'tardanzas': tardanzas,
        'justificados': justificados,
        'porcentaje_diaria': porcentaje_diaria,

        # Cálculo diario
        'dias': json.dumps(dias),  # Ej: '["Lunes", "Martes", ...]'
        'asistencia_diaria': json.dumps(asistencia_diaria), 

        # Estadísticas diarias
        'total_asistencias_hoy': total_asistencias_hoy,                                   
        'ausentes_hoy': ausentes_hoy,

        # Actividad reciente
        'actividad_reciente': actividad_reciente,
    }
    return render(request, 'asistencia/home.html', context)

# Vista para la lista de estudiantes

# Autenticación
def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
            else:
                messages.error(request, 'Usuario o contraseña incorrectos')
    else:
        form = LoginForm()

    return  render(request, 'asistencia/login.html', {'form': form})
def user_logout(request):
    logout(request)
    return redirect('home')

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Cuenta creada para {username}!')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'asistencia/register.html', {'form': form})

# Dashboard
@login_required
def dashboard(request):
    return redirect('home')

# Estudiantes
@login_required
def lista_estudiantes(request):
    curso_id = request.GET.get('curso', '')
    estudiantes = Estudiante.objects.all()
    if curso_id:
        estudiantes = estudiantes.filter(curso_id=curso_id)
    
    paginator = Paginator(estudiantes.order_by('apellido', 'nombre'), 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    cursos = Curso.objects.all().order_by('grado__descripcion', 'seccion')
    
    context = {
        'page_obj': page_obj,
        'cursos': cursos,
    }
    return render(request, 'asistencia/lista_estudiantes.html', context)

@login_required
def crear_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Estudiante creado exitosamente.')
            return redirect('lista_estudiantes')
    else:
        form = EstudianteForm()
        contex = {
            
        }
    
    return render(request, 'asistencia/form_estudiante.html', {
        'form': form, 
        'titulo': 'Crear Estudiante'
    })


@login_required
def editar_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    
    if request.method == 'POST':
        form = EstudianteForm(request.POST, instance=estudiante)
        if form.is_valid():
            form.save()
            messages.success(request, 'Estudiante actualizado exitosamente.')
            return redirect('lista_estudiantes')
    else:
        form = EstudianteForm(instance=estudiante)
    
    return render(request, 'asistencia/form_estudiante.html', 
                 {'form': form, 'titulo': 'Editar Estudiante', 'estudiante': estudiante})

@login_required
def eliminar_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    
    if request.method == 'POST':
        estudiante.delete()
        messages.success(request, 'Estudiante eliminado exitosamente.')
        return redirect('lista_estudiantes')
    
    return render(request, 'asistencia/confirmar_eliminar.html', 
                 {'objeto': estudiante, 'tipo': 'estudiante'})

# Asistencia
@login_required
def registro_asistencia(request):
    mostrar_estudiantes = False
    estudiantes = []
    fecha = None
    hora = None
    curso = None

    if request.method == 'POST':
        form = AsistenciaBusquedaForm(request.POST)
        if form.is_valid():
            fecha = form.cleaned_data['fecha']
            hora = form.cleaned_data['hora']
            curso = form.cleaned_data['curso']

            # Si el usuario seleccionó un curso, filtramos
            if curso:
                mostrar_estudiantes = True
                estudiantes = Estudiante.objects.filter(curso=curso).order_by('apellido', 'nombre')
    else:
        form = AsistenciaBusquedaForm()

    context = {
        'form': form,
        'mostrar_estudiantes': mostrar_estudiantes,
        'estudiantes': estudiantes,
        'fecha': fecha,
        'hora': hora,
        'curso': curso,
    }
    return render(request, 'asistencia/registro_asistencia.html', context)

@login_required
def guardar_asistencia(request):
    if request.method == 'POST':
        fecha_str = request.POST.get('fecha')
        hora_value = request.POST.get('hora')

        data_str = request.POST.get('asistencia_data')
        data = json.loads(data_str)
        print("DATA RECIBIDA:", data)  # <--- Para depurar

        
        # Obtén la instancia de HoraClase usando su numero_hora
        hora = get_object_or_404(HoraClase, numero_hora=int(hora_value))
        
        # Convertir la fecha a objeto date
        try:
            fecha = datetime.strptime(fecha_str, '%Y-%m-%d').date()
        except (ValueError, TypeError):
            messages.error(request, 'Fecha inválida.')
            return redirect('registro_asistencia')
        
        # Verificar que el usuario tenga perfil de maestro
        try:
            maestro = request.user.maestro
        except Exception:
            messages.error(request, 'No tienes un perfil de maestro asociado.')
            return redirect('home')
        
        # Procesar el JSON con los estados y observaciones de cada estudiante
        try:
            data = json.loads(request.POST.get('asistencia_data'))
            # data se espera como:
            # {
            #   "1": {"estado": "P", "observacion": "Texto..."},
            #   "2": {"estado": "A", "observacion": ""},
            #   ...
            # }
        except Exception:
            messages.error(request, 'Error al procesar los datos de asistencia.')
            return redirect('registro_asistencia')
        
        # Iterar sobre cada estudiante y actualizar o crear el registro de asistencia
        for estudiante_id, info in data.items():
            estado = info.get('estado', 'P')  # Por defecto "P" si no está
            observacion = info.get('observacion', '')  # Por defecto cadena vacía
            estudiante = get_object_or_404(Estudiante, pk=estudiante_id)
            
            Asistencia.objects.update_or_create(
                estudiante=estudiante,
                fecha=fecha,
                hora=hora,
                defaults={
                    'maestro': maestro,
                    'estado': estado,
                    'observacion': observacion,  # Guardar la observación
                }
            )
        
        messages.success(request, 'Asistencia registrada correctamente para todos los estudiantes.')
        return redirect('registro_asistencia')
    
    return redirect('registro_asistencia')




@login_required
def reporte_asistencia(request):
    total_estudiantes = Estudiante.objects.count()

    # Calcula los datos para los últimos 5 días (puedes ajustar a 7 o a lo que necesites)
    dias = []
    asistencia_diaria = []
    today = date.today()

    # Para mostrar el nombre del día en español
    dias_es = {
        'Monday': 'Lunes',
        'Tuesday': 'Martes',
        'Wednesday': 'Miércoles',
        'Thursday': 'Jueves',
        'Friday': 'Viernes',
        'Saturday': 'Sábado',
        'Sunday': 'Domingo'
    }

    # Aquí calculamos para los últimos 5 días
    for i in range(5):
        current_day = today - timedelta(days=4 - i)
        # Obtener el nombre del día traducido
        day_name = current_day.strftime("%A")
        dias.append(dias_es.get(day_name, day_name))
        
        # Filtrar las asistencias para ese día con estado 'P' (Presente)
        present_count = Asistencia.objects.filter(fecha=current_day, estado='P').count()
        
        # Puedes calcular el porcentaje de asistencia (si total_estudiantes > 0)
        if total_estudiantes > 0:
            porcentaje = round((present_count / total_estudiantes) * 100, 1)
        else:
            porcentaje = 0
        
        asistencia_diaria.append(porcentaje)

    # Otros datos para el dashboard (puedes ajustar según tu lógica)
    # Ejemplo: Totales generales, actividad reciente, etc.
    total_maestros = Maestro.objects.count()  # Reemplazar por una consulta real si es necesario
    total_asistencias = Asistencia.objects.count()
    # Ejemplo de conteos semanales (puedes calcularlos de forma similar)
    presentes = Asistencia.objects.filter(estado='P').count()
    ausentes = Asistencia.objects.filter(estado='A').count()
    tardanzas = Asistencia.objects.filter(estado='T').count()
    justificados = Asistencia.objects.filter(estado='J').count()

    # Tasa semanal (por ejemplo, porcentaje de presentes en la última semana)
    fecha_inicio = today - timedelta(days=7)
    asistencias_semana = Asistencia.objects.filter(fecha__gte=fecha_inicio)
    total_semana = asistencias_semana.count()
    if total_semana > 0:
        tasa_semana = round((presentes / total_semana) * 100, 1)
    else:
        tasa_semana = 0

    context = {
        'app_name': 'Sistema de Asistencia Escolar',
        'total_estudiantes': total_estudiantes,
        'total_maestros': total_maestros,
        'total_asistencias': total_asistencias,
        'asistencias_semana': asistencias_semana,
        'presentes': presentes,
        'ausentes': ausentes,
        'tardanzas': tardanzas,
        'justificados': justificados,
        'tasa_semana': tasa_semana,
        'dias': json.dumps(dias),  # Ej: '["Lunes", "Martes", ...]'
        'asistencia_diaria': json.dumps(asistencia_diaria),  # Ej: '[92, 88, 95, 90, 93]'
    }
    return render(request, 'asistencia/reporte_asistencia.html', context)

@login_required
def cargar_estudiantes_json(request):
    if request.method == 'POST':
        try:
            # Obtener y parsear los datos JSON
            json_data = request.POST.get('json_data')
            estudiantes_data = json.loads(json_data)
            
            # Contador de estudiantes creados
            estudiantes_creados = 0
            errores = []
            
            # Procesar cada estudiante
            for i, estudiante_data in enumerate(estudiantes_data):
                try:
                    # Validar campos obligatorios
                    if not all(key in estudiante_data for key in ['nombre', 'apellido', 'colegio', 'curso']):
                        errores.append(f"Estudiante #{i+1}: Faltan campos obligatorios")
                        continue
                    
                    # Validar que el colegio y curso existan
                    try:
                        colegio = Colegio.objects.get(pk=estudiante_data['colegio'])
                        curso = Curso.objects.get(pk=estudiante_data['curso'])
                    except (Colegio.DoesNotExist, Curso.DoesNotExist):
                        errores.append(f"Estudiante #{i+1}: Colegio o curso no encontrado")
                        continue
                    
                    # Crear el estudiante
                    Estudiante.objects.create(
                        nombre=estudiante_data['nombre'],
                        apellido=estudiante_data['apellido'],
                        fecha_nacimiento=estudiante_data.get('fecha_nacimiento'),
                        direccion=estudiante_data.get('direccion'),
                        telefono_contacto=estudiante_data.get('telefono_contacto'),
                        colegio=colegio,
                        curso=curso
                    )
                    
                    estudiantes_creados += 1
                    
                except Exception as e:
                    errores.append(f"Estudiante #{i+1}: {str(e)}")
            
            # Mostrar mensaje de éxito/error
            if estudiantes_creados > 0:
                messages.success(request, f'{estudiantes_creados} estudiantes creados exitosamente.')
            
            if errores:
                messages.warning(request, f'Se encontraron {len(errores)} errores. Revise el registro para más detalles.')
                for error in errores[:5]:  # Mostrar solo los primeros 5 errores
                    messages.error(request, error)
                if len(errores) > 5:
                    messages.error(request, f'... y {len(errores) - 5} errores más.')
            
            return redirect('lista_estudiantes')
            
        except json.JSONDecodeError:
            messages.error(request, 'Error al decodificar el JSON. Verifique el formato.')
            return redirect('crear_estudiante')
        except Exception as e:
            messages.error(request, f'Error inesperado: {str(e)}')
            return redirect('crear_estudiante')
    
    # Si no es POST, redirigir al formulario de creación
    return redirect('crear_estudiante')