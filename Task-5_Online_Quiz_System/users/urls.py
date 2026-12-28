from django.urls import path
from . import views


urlpatterns = [

    path(
        'register/',
        views.register_user,
        name='register'
    ),

    path(
        'profile/',
        views.my_profile,
        name='profile'
    ),

]