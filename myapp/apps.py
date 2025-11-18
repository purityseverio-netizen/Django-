from django.apps import AppConfig
from django.urls import path, include
from myapp  import views


class MyappConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'myapp'
