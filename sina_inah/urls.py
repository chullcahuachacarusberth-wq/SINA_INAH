from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect  # <--- Agregamos esto
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('perfil/', views.perfil_lector, name='perfil_lector'),
    path('dashboard/', views.dashboard_afluencia, name='dashboard_afluencia'),
    
    # Esta línea hace que cuando entres a la raíz, te redirija automáticamente al Login
    path('', lambda request: redirect('/accounts/login/')), 
]