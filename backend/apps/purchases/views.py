from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import Purchase
from .serializers import PurchaseCreateSerializer


class CreatePurchaseView(generics.CreateAPIView):
    queryset = Purchase.objects.all()
    serializer_class = PurchaseCreateSerializer
    permission_classes = [AllowAny]