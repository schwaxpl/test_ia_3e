from django.urls import path
from . import views

app_name = 'esport'

urlpatterns = [
    path('', views.home, name='home'),
    path('game/<slug:slug>/', views.game_detail, name='game_detail'),
    path('news/', views.news_list, name='news_list'),
    path('matches/', views.matches, name='matches'),
    path('contact/', views.contact, name='contact'),
]
