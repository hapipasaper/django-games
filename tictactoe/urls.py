from django.urls import path
from .views import tictactoe_view

urlpatterns = [
    path('', tictactoe_view, name='tictactoe_home'),
]