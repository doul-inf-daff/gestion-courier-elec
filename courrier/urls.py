
from django.urls import path
from . import views

app_name = 'courrier'
urlpatterns = [
    path('', views.index, name='index'),
    path('entrant/', views.courrier_entrant_list, name='courrier_entrant_list'),
    path('entrant/<int:pk>/', views.courrier_entrant_detail, name='courrier_entrant_detail'),
    path('entrant/create/', views.courrier_entrant_create, name='courrier_entrant_create'),
    path('entrant/<int:pk>/update/', views.courrier_entrant_update, name='courrier_entrant_update'),
    path('sortant/', views.courrier_sortant_list, name='courrier_sortant_list'),
    path('sortant/<int:pk>/', views.courrier_sortant_detail, name='courrier_sortant_detail'),
    path('sortant/create/', views.courrier_sortant_create, name='courrier_sortant_create'),
    path('sortant/<int:pk>/update/', views.courrier_sortant_update, name='courrier_sortant_update'),
]
