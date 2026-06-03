from django.urls import path

from .views import (
    CreateInvoiceView,
    SaleDetailView,
    InvoicePDFView
)

urlpatterns = [

    path(
        'create-invoice/',
        CreateInvoiceView.as_view(),
        name='create-invoice'
    ),

    path(
        '<str:invoice_number>/',
        SaleDetailView.as_view(),
        name='invoice-detail'
    ),

    path(
        '<str:invoice_number>/pdf/',
        InvoicePDFView.as_view(),
        name='invoice-pdf'
    ),
]