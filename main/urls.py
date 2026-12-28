from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('choose-type/', views.choose_complaint_type, name='choose_type'),

    path('submit/', views.submit_complaint, name='submit'),

    path(
        'success/<str:complaint_id>/',
        views.success_view,
        name='success'
    ),

    path('track/', views.track_complaint, name='track'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),

    path('register/', views.register_view, name='register'),

    path('contact/', views.contact_view, name='contact'),
]