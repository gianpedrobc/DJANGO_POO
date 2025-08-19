from django.urls import path
from . import views

urlpatterns = [
    path('inicio/', views.inicio, name='inicio'),
    path('sobre/', views.sobre, name='sobre'),
    path('redirecionar/', views.redirecionar, name='redirecionar'),
    path('produto/<int:id>/', views.produto, name='produto'),
    path("bemvindo/", views.bemvindo, name='bemvindo'),

]
