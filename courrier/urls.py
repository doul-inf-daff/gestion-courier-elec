
from django.urls import path
from . import views

app_name = 'courrier'
urlpatterns = [
    path('', views.index, name='index'),
    path('entrant/', views.courrier_entrant_list, name='courrier_entrant_list'),
    path('sortant/', views.courrier_sortant_list, name='courrier_sortant_list'),
]
