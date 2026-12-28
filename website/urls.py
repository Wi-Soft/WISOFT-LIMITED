from django.urls import path
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('home/', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('signup/', views.register, name='register'),
    path('signup/verify/', views.verify_signup, name='verify_signup'),
    path('signup/resend/', views.resend_signup_code, name='resend_signup_code'),
    path('signin/', views.signin, name='signin'),
    path('logout/', views.signout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('footer/', views.footer, name='footer'),
    path('market/', views.market, name='market'),
    path('contact/', views.contact, name='contact'),
    path('project/', views.project, name='project'),
    path('header/', views.header, name='header'),
    path('forgetpass/', auth_views.PasswordResetView.as_view(
        template_name='forgetpass.html',
        email_template_name='registration/password_reset_email.html',
        subject_template_name='registration/password_reset_subject.txt',
        success_url=reverse_lazy('password_reset_done'),
    ), name='forgetpass'),
    path('forgetpass/done/', auth_views.PasswordResetDoneView.as_view(
        template_name='registration/password_reset_done.html',
    ), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='registration/password_reset_confirm.html',
        success_url=reverse_lazy('password_reset_complete'),
    ), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(
        template_name='registration/password_reset_complete.html',
    ), name='password_reset_complete'),

]
