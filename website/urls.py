from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('signup/', views.register, name='register'),
    path('signin/', views.signin, name='signin'),
    path('logout/', views.signout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('footer/', views.footer, name='footer'),
    path('order/', views.order, name='order'),
    path('hm-design/', views.hm_design, name='hm_design'),
    path('my-orders/', views.orders, name='my_orders'),
    path('market/', views.market, name='market'),
    path('contact/', views.contact, name='contact'),
]
