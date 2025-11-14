from django.urls import path
from . import views 

urlpatterns = [
    path('employees/', views.EmployeeListCreateAPIView.as_view(), name='employees'),
]
