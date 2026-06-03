from rest_framework import serializers
from .models import Purchase, PurchaseItem
from apps.products.models import Product, StockTransaction


class PurchaseItemCreateSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField()
    rate = serializers.DecimalField(max_digits=10, decimal_places=2)


class PurchaseCreateSerializer(serializers.Serializer):
    supplier_id = serializers.IntegerField()
    items = PurchaseItemCreateSerializer(many=True)

    def create(self, validated_data):

        supplier_id = validated_data["supplier_id"]
        items = validated_data["items"]

        invoice_number = f"PUR-{Purchase.objects.count() + 1:04d}"

        purchase = Purchase.objects.create(
            supplier_id=supplier_id,
            invoice_number=invoice_number
        )

        total_amount = 0

        for item in items:

            product = Product.objects.get(
                id=item["product_id"]
            )

            quantity = item["quantity"]
            rate = item["rate"]

            amount = quantity * rate

            total_amount += amount

            PurchaseItem.objects.create(
                purchase=purchase,
                product=product,
                quantity=quantity,
                rate=rate,
                amount=amount
            )

            # Increase Stock

            product.current_stock += quantity
            product.save()

            # Stock Transaction

            # StockTransaction.objects.create(
            #     product=product,
            #     quantity=quantity,
            #     transaction_type="IN",
            #     remarks=f"Purchase Invoice {invoice_number}"
            # )

        purchase.total_amount = total_amount
        purchase.save()

        return purchase