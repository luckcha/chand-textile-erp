from rest_framework import serializers
from .models import Sale, SaleItem
from apps.products.models import Product, StockTransaction


class SaleItemCreateSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField()
    rate = serializers.DecimalField(max_digits=10, decimal_places=2)


class SaleCreateSerializer(serializers.Serializer):

    customer_id = serializers.IntegerField()
    items = SaleItemCreateSerializer(many=True)

    def create(self, validated_data):

        customer_id = validated_data["customer_id"]
        items = validated_data["items"]

        invoice_number = f"INV-{Sale.objects.count() + 1:04d}"

        sale = Sale.objects.create(
            customer_id=customer_id,
            invoice_number=invoice_number
        )

        subtotal = 0
        gst_total = 0

        for item in items:

            product = Product.objects.get(
                id=item["product_id"]
            )

            quantity = item["quantity"]
            rate = item["rate"]

            amount = quantity * rate

            gst = amount * 18 / 100

            subtotal += amount
            gst_total += gst

            SaleItem.objects.create(
                sale=sale,
                product=product,
                quantity=quantity,
                rate=rate,
                gst_percent=18,
                amount=amount
            )

            product.current_stock -= quantity
            product.save()

            StockTransaction.objects.create(
                product=product,
                quantity=quantity,
                transaction_type="OUT",
                remarks=f"Sale Invoice {invoice_number}"
            )

        sale.subtotal = subtotal
        sale.gst_amount = gst_total
        sale.grand_total = subtotal + gst_total
        sale.save()

        return sale


# -----------------------------
# Invoice Detail Serializers
# -----------------------------

class SaleItemDetailSerializer(serializers.ModelSerializer):

    product_name = serializers.CharField(
        source='product.name',
        read_only=True
    )

    class Meta:
        model = SaleItem

        fields = [
            'product_name',
            'quantity',
            'rate',
            'amount'
        ]


class SaleDetailSerializer(serializers.ModelSerializer):

    customer_name = serializers.CharField(
        source='customer.name',
        read_only=True
    )

    items = SaleItemDetailSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Sale

        fields = [
            'invoice_number',
            'customer_name',
            'sale_date',
            'subtotal',
            'gst_amount',
            'grand_total',
            'items'
        ]