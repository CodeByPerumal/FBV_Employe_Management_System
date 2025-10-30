from django.shortcuts import render, redirect
from emp.models import *
from emp.forms import *

def show_view(request):
    emp = Employee.objects.all()
    return render(request, 'index.html', {'employee':emp})
    
def insert_view(request):
    form = EmployeeForm()
    if request.method=='POST':
        form= EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('/')
    else:
        form = EmployeeForm()
    return render(request, 'insert.html', {'form':form })

def delete_view(request, pk):
    emp = Employee.objects.get(id=pk)
    emp.delete()
    return redirect('/')

def update_view(request, pk):
    emp = Employee.objects.get(id=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=emp)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = EmployeeForm(instance=emp)
    return render(request, 'update.html', {'form': form})
