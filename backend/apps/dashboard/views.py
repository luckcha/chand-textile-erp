from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from django.utils import timezone

from apps.products.models import Product, Customer
from apps.suppliers.models import Supplier
from apps.sales.models import Sale
from apps.purchases.models import Purchase


class DashboardView(APIView):

    permission_classes = [AllowAny]

    def get(self, request):

        # Inventory Value

        inventory_value = 0

        for product in Product.objects.all():
            inventory_value += (
                product.current_stock * product.buy_price
            )

        # Today's Sales

        today_sales = Sale.objects.filter(
            sale_date=timezone.now().date()
        ).count()

        # Today's Purchases

        today_purchases = Purchase.objects.filter(
            purchase_date=timezone.now().date()
        ).count()

        # Low Stock Products

        low_stock_products = Product.objects.filter(
            current_stock__lt=50
        )

        data = {
            "total_products": Product.objects.count(),
            "total_customers": Customer.objects.count(),
            "total_suppliers": Supplier.objects.count(),

            "total_sales": Sale.objects.count(),
            "today_sales": today_sales,

            "total_purchases": Purchase.objects.count(),
            "today_purchases": today_purchases,

            "inventory_value": inventory_value,

            "low_stock_products": [
                {
                    "id": product.id,
                    "name": product.name,
                    "stock": product.current_stock
                }
                for product in low_stock_products
            ]
        }

        return Response(data)