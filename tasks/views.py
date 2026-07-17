from django.shortcuts import render, redirect
from django.http import HttpResponse
import datetime
from django.shortcuts import get_object_or_404
from .forms import TaskForm, RegisterForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from.models import Task

# Create your views here.
def register_view(request):
    if request.user.is_authenticated:
        messages.warning(request, 'Already signed In!!')
        return redirect('home')
    
    form = RegisterForm()
    errors = None
    
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, 'Account created and login successfully!!')
                return redirect('home')
            else:
                message.error(request, 'Invalid Username or password!!')
                return redirect('home')
        else:
                
            errors = form.errors.as_data()
            message.error(request, errors)
            return redirect('register')
        
    context ={
        'form':form,
        'errors': errors
    }
    return render(request, 'register.html', context)
    
    
@login_required(login_url='login')  
def home(request):
    date = datetime.datetime.now()
    h = int(date.strftime('%H'))
    
    msg ='Good'
    
    if h < 12:
        msg += 'Morning'
        
    elif h < 16:
        msg += 'Afternoon'
        
    elif h < 18:
        msg += 'Evening'
        
    else:
        msg += 'Night'
        
        
    greeting = f'{msg}!{request.user.username}' 
    tasks = Task.objects.filter().order_by('-created_at')
    # Read everything from the database and store it in a variable called tasks
    
    
    
    context = {
        'greeting': greeting,
        'tasks': tasks
    }
    
    
    return render(request, 'home.html', context)

def login_view(request):
    if request.user.is_authenticated:
        messages.success(request, 'Authentication successful!!')
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password!!')
            return redirect('login')
        
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'Logout successful!!')
    
    return redirect('login')

@login_required(login_url='login')
def add_task(request):
    forms = TaskForm()
    if request.method == "POST":
        
        forms = TaskForm(request.POST)
        # =====================================
        # check for form validation
        # =====================================
        if forms.is_valid():
           instance = forms.save(commit=False)
           instance.user = request.user
           instance.save()
           messages.success(request, 'Tasks Added successfully!!')
           
           return redirect('home')
        else:
            errors = forms.errors.as_data()
            messages.error(request, errors)
            return redirect('add_task')
    context ={
        'forms': forms
    }
        
    return render(request, 'add_task.html', context)

@login_required(login_url='login')
def filter_tasks(request, foo):
    if foo == "true":
        tasks = Task.objects.filter(done=True, user = request.user).order_by('-created_at')
    elif foo == 'false':
        tasks = Task.objects.filter(done=False, user = request.user).order_by('-created_at')
    else:
        tasks = Task.objects.filter(done=True, user = request.user).order_by('-created_at') 
    
    context = {
        'tasks':tasks
    }
    return render(request,'home.html', context)

@login_required(login_url='login')
def update_task(request, task_id):
    task = get_object_or_404(Task, id=pk, user= request.user)
    form = TaskForm(instance=task)
    task = Task.objects.get(id=task_id)
    # task = get_object_or_404(Task, id=task_id)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messag.success(requst, 'successfully updated Task')
            return redirect('home')
        
        else:
            return redirect('task, task_id=task_id')
    
    context = {
        'task': task
    }
    
    return render(request, 'update_task.html', context)

@login_required(login_url='login')
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    messages.success(request, 'Task deleted successfully!!')
    return redirect('home')
