from django.urls import path
from finance.views import (
    CreatedFinanceView,
    ReadFinanceView,
    DeleteFinanceView,
    UpdateFinanceView
)

urlpatterns = [
    path('create_finance/', CreatedFinanceView.as_view(), name='create'),
    path('finance_list/', ReadFinanceView.as_view(), name='finance_list'),
    path('finance_list/<int:id>/update/', UpdateFinanceView.as_view(), name='update'),
    path('finance_list/<int:id>/delete/', DeleteFinanceView.as_view(), name='delete'),
]