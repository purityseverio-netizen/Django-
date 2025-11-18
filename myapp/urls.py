from django.urls import path
from myapp import views

urlpatterns = [
    path('',views.home, name='home'),
    path( 'about/',views.about, name='about'),
    path( 'contact/',views.contact, name='contact us'),
    path( 'services/',views.services, name='services'),
    path( 'gallery/',views.gallery, name='gallery'),
]