# asistencia/forms/login_form.py
from django import forms

# Formulario para el login del usuario

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150, label="Nombre de usuario")
    password = forms.CharField(widget=forms.PasswordInput, label="Contraseña")
