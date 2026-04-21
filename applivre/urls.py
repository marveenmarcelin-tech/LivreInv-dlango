from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste, name='liste'),
    path('create/', views.create_livre, name='create'),
    path('update/<int:id>/', views.update_livre, name='update'),
    path('delete/<int:id>/', views.delete_livre, name='delete'),

    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]