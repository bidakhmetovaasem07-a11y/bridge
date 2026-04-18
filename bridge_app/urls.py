from django.urls import path
from . import views

urlpatterns = [
    # Это привяжет твою главную страницу к пустому пути (127.0.0.1:8000)
    path('', views.index, name='index'),
    path('profile/', views.profile_view, name='profile'),
]