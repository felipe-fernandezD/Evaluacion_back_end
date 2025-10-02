from django.urls import path
from . import views

app_name = 'tareas'

urlpatterns = [
    path('', views.TareaLista.as_view(), name='tarea_list'),
    path('nueva/',views.TareaCrear.as_view(), name='tarea_create'),
    path('<int:pk>/', views.TareaDetalle.as_view(), name='tarea_detail'),
    path('<int:pk>/editar/', views.TareaEditar.as_view(), name='tarea_update'),
    path('<int:pk>/eliminar/', views.TareaEliminar.as_view(), name='tarea_delete'),
    ]