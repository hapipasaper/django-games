from django.urls import path
from .views import guess_view

urlpatterns = [
    path('', guess_view, name='guess_home'),
]