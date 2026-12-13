from django.shortcuts import render, redirect
from .models import Employee
from .forms import EmployeeForm

from django.views.generic import ListView
from django.views.generic import DetailView


# Add Employee
def employee_create(request):

    if request.method == "POST":
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('employee_list')

    else:
        form = EmployeeForm()

    return render(
        request,
        'employee_form.html',
        {'form': form}
    )


# Display Employee List
class EmployeeListView(ListView):
    model = Employee
    template_name = 'employee_list.html'
    context_object_name = 'employees'


# Display Employee Details
class EmployeeDetailView(DetailView):
    model = Employee
    template_name = 'employee_detail.html'
    context_object_name = 'employee'