from django.http import HttpResponse

from reportlab.pdfgen import canvas

from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import Sale
from .serializers import (
    SaleCreateSerializer,
    SaleDetailSerializer
)


class CreateInvoiceView(generics.CreateAPIView):

    queryset = Sale.objects.all()

    serializer_class = SaleCreateSerializer

    permission_classes = [AllowAny]


class SaleDetailView(generics.RetrieveAPIView):

    queryset = Sale.objects.all()

    serializer_class = SaleDetailSerializer

    permission_classes = [AllowAny]

    lookup_field = 'invoice_number'


class InvoicePDFView(generics.RetrieveAPIView):

    queryset = Sale.objects.all()

    permission_classes = [AllowAny]

    lookup_field = 'invoice_number'

    def get(self, request, *args, **kwargs):

        sale = self.get_object()

        response = HttpResponse(
            content_type='application/pdf'
        )

        response[
            'Content-Disposition'
        ] = f'attachment; filename="{sale.invoice_number}.pdf"'

        p = canvas.Canvas(response)

        y = 800

        p.setFont("Helvetica-Bold", 18)
        p.drawString(200, y, "CHAND TEXTILES")

        y -= 50

        p.setFont("Helvetica", 12)

        p.drawString(
            50,
            y,
            f"Invoice No: {sale.invoice_number}"
        )

        y -= 20

        p.drawString(
            50,
            y,
            f"Customer: {sale.customer.name}"
        )

        y -= 20

        p.drawString(
            50,
            y,
            f"Date: {sale.sale_date}"
        )

        y -= 40

        p.drawString(50, y, "Items")

        y -= 30

        for item in sale.items.all():

            p.drawString(
                50,
                y,
                item.product.name
            )

            p.drawString(
                250,
                y,
                f"Qty: {item.quantity}"
            )

            p.drawString(
                350,
                y,
                f"Rate: {item.rate}"
            )

            p.drawString(
                450,
                y,
                f"Amt: {item.amount}"
            )

            y -= 25

        y -= 20

        p.drawString(
            50,
            y,
            f"Subtotal: {sale.subtotal}"
        )

        y -= 20

        p.drawString(
            50,
            y,
            f"GST: {sale.gst_amount}"
        )

        y -= 20

        p.drawString(
            50,
            y,
            f"Grand Total: {sale.grand_total}"
        )

        y -= 50

        p.drawString(
            50,
            y,
            "Thank You For Your Business"
        )

        p.save()

        return response