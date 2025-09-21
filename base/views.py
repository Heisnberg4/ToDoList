from django.shortcuts import render, get_object_or_404,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Task
from .forms import TaskForm, RegisterForm
# Create your views here.

@login_required(login_url='login')
def main(request):
    tasks = Task.objects.none()
    
    if request.user.is_authenticated:
        tasks = Task.objects.filter(user=request.user)

        status = request.GET.get('status')
        if status == 'completed':
            tasks = tasks.filter(complete=True)
        elif status == "not_completed":
            tasks = tasks.filter(complete=False)

        query = request.GET.get('q')
        if query:
            tasks = tasks.filter(title__icontains=query)

    tasks = tasks.order_by('-id')
    return render(request, 'base/main.html', {'tasks' : tasks})


def register_page(request):
    if request.user.is_authenticated:
        return redirect('main')
    
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user =  form.save()
            login(request, user)
            return redirect('main')
        else:
            messages.error(request, "Please correct the error below.")
    return render(request, 'base/register.html', {'form' : form})


def login_page(request):
    if request.user.is_authenticated:
        return redirect('main')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('main')
        else:
            messages.error(request, 'Username Or Password is Incorrect')
    return render(request, 'base/login.html')


def logout_page(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    return render(request, 'base/task_detail.html', {'task' : task})

@login_required(login_url='login')
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, 'Task added successfully ✅')
            return redirect('main')
    else:
        form = TaskForm()
    return render(request, 'base/task_form.html', {'form' : form})

@login_required(login_url='login')
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('main')
    else:
        form = TaskForm(instance=task)
    return render(request, 'base/task_update.html', {'form': form})

@login_required(login_url='login')
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.error(request, "Task deleted ❌")
        return redirect('main')
    return render(request, 'base/task_delete.html', {'task' : task})

@login_required(login_url='login')
def profile_page(request):
    user = request.user
    tasks = Task.objects.filter(user=user)
    context = {
        'user' : user,
        'tasks_count' : tasks.count(),
        'completed_tasks' : tasks.filter(complete=True).count(),
        'not_completed_tasks' : tasks.filter(complete=False).count(),
    }
    return render(request, 'base/profile.html', context)

