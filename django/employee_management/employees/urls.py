from django.urls import path

from .views import (
    employee_create,
    EmployeeListView,
    EmployeeDetailView
)

urlpatterns = [

    path(
        'add/',
        employee_create,
        name='employee_add'
    ),

    path(
        '',
        EmployeeListView.as_view(),
        name='employee_list'
    ),

    path(
        '<int:pk>/',
        EmployeeDetailView.as_view(),
        name='employee_detail'
    ),

]