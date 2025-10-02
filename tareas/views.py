from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Tarea
from .forms import TareaForm
# Create your views here.
class TareaLista(ListView):
    model = Tarea
    template_name = 'tareas/tarea_list.html'
    context_object_name = 'tareas'
    paginate_by = 10
    ordering = ['-fecha_creacion']

class TareaDetalle(DetailView):
    model = Tarea
    template_name = 'tareas/tarea_detail.html'
    context_object_name = 'tarea'
    
class TareaCrear(CreateView):
    model = Tarea
    form_class = TareaForm
    template_name = 'tareas/tarea_form.html'
    
class TareaEditar(UpdateView):
    model = Tarea
    form_class = TareaForm
    template_name = 'tareas/tarea_form.html'
    
    
class TareaEliminar(DeleteView):
    model = Tarea
    template_name = 'tareas/tarea_confirm_delete.html'
    context_object_name = 'tarea'
    success_url = reverse_lazy('tarea:tarea_list')