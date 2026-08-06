from django.urls import path
from . import views

app_name = 'wedding_app'

urlpatterns = [
    path('', views.invitation, name='invitation'),
]