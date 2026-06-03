from django.urls import path

from .views import (
    SalesReportView,
    ProfitReportView,
    StockReportView,
    RecentSalesView,
    LowStockView,
    MonthlySalesView
)

urlpatterns = [

    path(
        "sales/",
        SalesReportView.as_view(),
        name="sales-report"
    ),

    path(
        "profit/",
        ProfitReportView.as_view(),
        name="profit-report"
    ),

    path(
        "stock/",
        StockReportView.as_view(),
        name="stock-report"
    ),

    path(
        "recent-sales/",
        RecentSalesView.as_view(),
        name="recent-sales"
    ),

    path(
        "low-stock/",
        LowStockView.as_view(),
        name="low-stock"
    ),

    path(
        "monthly-sales/",
        MonthlySalesView.as_view(),
        name="monthly-sales"
    ),
]