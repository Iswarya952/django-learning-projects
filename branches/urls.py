from django.urls import path
from . import views
from .views import email_view

urlpatterns = [
    path('', views.home, name='home'),
   # path('login/', views.login_view, name='login'),
    path('loginverify/', views.loginverify, name='loginverify'),
    path('signup/', views.signup, name="signup"),
  path('send-email/', email_view, name='send_email'),
  path('users/', views.users_view, name='users'),
]
