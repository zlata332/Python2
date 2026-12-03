from django.urls import path
from . import views

urlpatterns = [
    path('book_list/', views.BookListView.as_view(), name='book_list'),
    path('about_me/', views.AboutMeView.as_view(), name='about_me'),
    path('contacts/', views.ContactsView.as_view(), name='contacts'),
    path('', views.BookListView.as_view(), name='home'),
    path('book/<int:pk>/', views.BookDetailView.as_view(), name='book_detail'),
]