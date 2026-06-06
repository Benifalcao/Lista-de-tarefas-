from django.shortcuts import render, redirect, get_object_or_404
from .models import Task, Category, Tag, TaskDetail
from .forms import TaskForm, CategoryForm, TagForm

def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'polls/task_list.html', {'tasks': tasks})

def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task_salva = form.save()
            
            TaskDetail.objects.create(
                task=task_salva,
                additional_notes="Nota automática de criação.",
                priority=1
            )
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'polls/task_form.html', {'form': form})

def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = CategoryForm()
    return render(request, 'polls/category_form.html', {'form': form})

def tag_create(request):
    if request.method == 'POST':
        form = TagForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TagForm()
    return render(request, 'polls/category_form.html', {'form': form})

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete() 
        return redirect('task_list') 
    # Mude para testar se ele encontra o arquivo direto na raiz de templates caso a subpasta tenha bugado
    return render(request, 'polls/task_delete.html', {'task': task})