from django.urls import path
from .views import views


urlpatterns = [
    
    path('login/',views.UserRegisterView.as_view()),

    path('register/',views.LoginView.as_view()),

]