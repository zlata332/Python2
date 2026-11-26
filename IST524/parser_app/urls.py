from django.urls import path
from . import views

urlpatterns = [
    path('rawg_game_list/', views.RawgListView.as_view(), name='rawg_list'),
    path('form_parser/', views.RawgFormView.as_view(), name='rawg_form'),
]