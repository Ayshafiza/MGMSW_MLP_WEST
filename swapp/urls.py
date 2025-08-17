from django.contrib import admin
from django.urls import path
from . views import *
urlpatterns = [
    path('index',index,name='index'),
    path('portfolio_details/<int:id>/',portfolio_details,name='portfolio_details'),
    path('',user_login,name='user_login'),
    path('register',register,name='register'),
    path('admin_dashboard',admin_dashboard,name='admin_dashboard'),
    path('update/<int:id>/',updateservice,name='update'),
    path('delete/<int:id>/',delete,name='delete'),
    path('extraimages',extraimages,name='extraimages')
    # path('service/<int:id>/',portfolio_details,name='service')
]