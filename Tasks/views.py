from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

from .models import Tasks
from .forms import TasksForm

def register(request):

    form = UserCreationForm(request.POST or None)

    if form.is_valid():

        user = form.save()

        login(request, user)

        return redirect('Tasks:tasks_list')

    return render(
        request,
        'Tasks/register.html',
        {'form': form}
    )
@login_required
def tasks_list(request):

    tasks = Tasks.objects.all()

    context = {
        'tasks': tasks,
    }

    return render(request, 'Tasks/tasks_list.html', context)

@login_required
def task_details(request, id):

    task = get_object_or_404(Tasks, id=id)

    return render(request, 'Tasks/task_details.html', {
        'task': task
    })

@login_required
def create_task(request):
    form = TasksForm(request.POST or None)

    if form.is_valid():
        task=form.save(commit=False)
        task.owner = request.user
        task.save()
        messages.success(request,"Craeted Successfully")
        return redirect('Tasks:tasks_list')

    return render(request, 'Tasks/create_task.html', {'form': form, 'action': 'Create'})

@login_required
def edit_task(request,id):
    task=get_object_or_404(Tasks,id=id , owner=request.user)
    form=TasksForm(request.POST or None , instance=task)
    if form.is_valid():
        form.save()
        messages.success(request,"Updated Successfuly")
        return redirect("Tasks:tasks_list")
    return render(request,"Tasks/create_task.html",{"form":form , "action":"Edit"} )

@login_required
def delete_task(request,id):
    task=get_object_or_404(Tasks,id=id , owner=request.user)
    if request.method == "POST":
        task.delete()
        messages.success(request,"deleted Successfully")
        return redirect("Tasks:tasks_list")
    return render(request,"Tasks/delete_confirm.html",{"task":task})

