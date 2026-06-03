from django.urls import path
from .views import CreatePurchaseView

urlpatterns = [
    path(
        'create-purchase/',
        CreatePurchaseView.as_view(),
        name='create-purchase'
    ),
]