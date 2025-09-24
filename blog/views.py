from django.shortcuts import render, redirect
from .models import Autor, Categoria, Post
from .forms import AutorForm, CategoriaForm, PostForm, BusquedaForm

# Página de inicio
def index(request):
    return render(request, "index.html")


# Crear autor
def crear_autor(request):
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = AutorForm()
    return render(request, "crear_autor.html", {"form": form})


# Crear categoría
def crear_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = CategoriaForm()
    return render(request, "crear_categoria.html", {"form": form})


# Crear post
def crear_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = PostForm()
    return render(request, "crear_post.html", {"form": form})


# Buscar posts
def buscar_post(request):
    resultados = []
    if request.method == "GET":
        form = BusquedaForm(request.GET)
        if form.is_valid():
            query = form.cleaned_data["query"]
            resultados = Post.objects.filter(titulo__icontains=query)
    else:
        form = BusquedaForm()
    return render(request, "buscar_post.html", {"form": form, "resultados": resultados})
