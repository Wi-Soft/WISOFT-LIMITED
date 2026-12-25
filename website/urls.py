from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('home/', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('signup/', views.register, name='register'),
    path('signin/', views.signin, name='signin'),
    path('logout/', views.signout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('footer/', views.footer, name='footer'),
    path('market/', views.market, name='market'),
    path('contact/', views.contact, name='contact'),
    path('project/', views.project, name='project'),
    path('header/', views.header, name='header'),

]
