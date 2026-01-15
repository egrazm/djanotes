from django.shortcuts import render, redirect
from .models import Nota

def lista_notas(request):
    notas = Nota.objects.order_by("-creada")
    return render(request, "notas/lista.html", {"notas": notas})

def crear_nota(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo", "").strip()
        contenido = request.POST.get("contenido", "").strip()
        if titulo:
            Nota.objects.create(titulo=titulo, contenido=contenido)
            return redirect("lista_notas")
    return render(request, "notas/crear.html")
