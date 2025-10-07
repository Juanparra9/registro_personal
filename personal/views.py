from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Persona
from .forms import PersonaForm


def lista_personas(request):
    # Ordenamos por fecha_de_registro
    personas_list = Persona.objects.all().order_by('-fecha_de_registro')
    paginator = Paginator(personas_list, 10)
    page = request.GET.get('page', 1)
    
    try:
        personas = paginator.page(page)
    except (PageNotAnInteger, EmptyPage):
        personas = paginator.page(1)
    
    return render(request, 'personas/persona_list.html', {'personas': personas})


def create_persona(request):
    form = PersonaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('personas:lista')  # Ajusta el namespace según tu urls.py
    return render(request, 'personas/persona_form.html', {'form': form})


def edit_persona(request, pk):
    persona = get_object_or_404(Persona, pk=pk)
    form = PersonaForm(request.POST or None, instance=persona)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('personas:lista')
    return render(request, 'personas/persona_form.html', {'form': form})


def delete_persona(request, pk):
    persona = get_object_or_404(Persona, pk=pk)
    if request.method == 'POST':
        persona.delete()
        return redirect('personas:lista')
    return render(request, 'personas/persona_confirm_delete.html', {'persona': persona})

def inicio(request):
    """Vista para la página de inicio del Sistema de Registro de Personal."""
    context = {
        'sistema': 'Sistema de Registro de Personal',
        'descripcion': 'Gestión integral de personal - SENA',
    }
    return render(request, 'home.html', context)

def inicio(request):
    """Vista para la página de inicio del Sistema de Registro de Personal."""
    context = {
        'nombre_sistema': 'Sistema de Registro de Personal',
        'descripcion': 'Gestión de Registro'
    }
    return render(request, 'inicio.html', context)