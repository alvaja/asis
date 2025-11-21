def menu_context(request):
    """
    Proporciona variables contextuales para la navegación e interfaz.
    """
    context = {
        'app_name': 'Sistema de Asistencia Escolar',
        'is_authenticated': request.user.is_authenticated,
    }
    if request.user.is_authenticated:
        try:
            maestro = request.user.maestro  # Asegúrate de que este atributo exista
            context['is_maestro'] = True
            context['maestro'] = maestro
        except Exception:
            context['is_maestro'] = False
    return context