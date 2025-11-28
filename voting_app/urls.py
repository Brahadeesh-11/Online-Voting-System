# voting_app/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'voting_app'

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='voting_app/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='voting_app:index'), name='logout'),
    path('vote/', views.vote_view, name='vote'),
    path('results/', views.results, name='results'),
    path('success/', views.success, name='success'),
]
