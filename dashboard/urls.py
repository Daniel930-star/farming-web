from django.contrib import admin
from django.urls import path,include

from dashboard import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.index, name='home'),
    path('environment/', views.environment, name='environment'),
    path('irrigation/', views.irrigation, name='irrigation'),
    path('lighting/', views.lighting, name='lighting'),
    path('fertilizer/', views.fertilizer, name='fertilizer'),
    path('alerts/', views.alerts, name='alerts'),
    path('settings/', views.settings, name='settings'),
    path('dashboard/toggle-actuator/', views.toggle_actuator, name='toggle_actuator'),
    path('disease/', views.disease_view, name='disease'),
    path('disease-scan/', views.disease_scan, name='disease_scan'),
    path('disease-history/', views.disease_history, name='disease_history'),
]
