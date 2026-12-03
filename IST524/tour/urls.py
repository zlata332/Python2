from django.urls import path
from . import views

urlpatterns = [
    path('', views.TourListView.as_view(), name='tour_list'),
    path('tour/<int:tour_id>/', views.TourDetailView.as_view(), name='tour_detail'),
]