from django.urls import path
from . import views

app_name = 'post'

urlpatterns = [
    path('', views.post_list, name='list'),
    path('post/<int:id>/', views.post_detail, name='detail'),
    path('post/<int:id>/comment/', views.add_comment, name='add_comment'),
    path('post/create/', views.post_create, name='create'),
]
