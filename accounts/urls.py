from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('google/login/', views.google_redirect, name='google_redirect'),
    path('google/callback/', views.google_callback, name='google_callback'),
    path('second-google/login/', views.second_google_redirect, name='second_google_redirect'),
    path('second-google/callback/', views.second_google_callback, name='second_google_callback'),
]
