from django.urls import path

from . import views

urlpatterns = [

    path('projects/',views.EmployeeListCreateView.as_view()),
    path('projects/<str:uuid>/',views.EmployeeRetrieveUpdateDestroyView.as_view()),
    
]