from django.urls import path
from . import views
urlpatterns = [
    path('students/', views.studentView),
    path('students/<int:pk>/', views.studentDetailView),

    path('employees/', views.EmployeesView.as_view()),
    path('employees/<int:pk>/', views.EmployeesDetailView.as_view()) 
]