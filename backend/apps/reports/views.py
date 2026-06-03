from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from apps.sales.models import Sale, SaleItem
from apps.products.models import Product


class SalesReportView(APIView):

    permission_classes = [AllowAny]

    def get(self, request):

        sales = Sale.objects.all()

        total_revenue = 0

        invoices = []

        for sale in sales:

            total_revenue += sale.grand_total

            invoices.append({
                "invoice_number": sale.invoice_number,
                "customer": sale.customer.name,
                "date": sale.sale_date,
                "amount": sale.grand_total
            })

        data = {
            "total_sales": sales.count(),
            "total_revenue": total_revenue,
            "invoices": invoices
        }

        return Response(data)


class ProfitReportView(APIView):

    permission_classes = [AllowAny]

    def get(self, request):

        sale_items = SaleItem.objects.all()

        total_revenue = 0
        total_cost = 0
        total_profit = 0

        items = []

        for item in sale_items:

            revenue = item.rate * item.quantity

            cost = (
                item.product.buy_price *
                item.quantity
            )

            profit = revenue - cost

            total_revenue += revenue
            total_cost += cost
            total_profit += profit

            items.append({
                "product": item.product.name,
                "quantity": item.quantity,
                "revenue": revenue,
                "cost": cost,
                "profit": profit
            })

        data = {
            "total_revenue": total_revenue,
            "total_cost": total_cost,
            "total_profit": total_profit,
            "items": items
        }

        return Response(data)


class StockReportView(APIView):

    permission_classes = [AllowAny]

    def get(self, request):

        products = Product.objects.all()

        total_stock_value = 0

        items = []

        for product in products:

            stock_value = (
                product.current_stock *
                product.buy_price
            )

            total_stock_value += stock_value

            items.append({
                "product": product.name,
                "sku": product.sku,
                "stock": product.current_stock,
                "buy_price": product.buy_price,
                "stock_value": stock_value
            })

        data = {
            "total_products": products.count(),
            "total_stock_value": total_stock_value,
            "items": items
        }

        return Response(data)


# ==========================================
# Recent Sales Widget
# ==========================================

class RecentSalesView(APIView):

    permission_classes = [AllowAny]

    def get(self, request):

        sales = Sale.objects.order_by("-id")[:5]

        data = []

        for sale in sales:

            data.append({
                "invoice_number": sale.invoice_number,
                "customer": sale.customer.name,
                "amount": sale.grand_total,
                "date": sale.sale_date
            })

        return Response(data)


# ==========================================
# Low Stock Widget
# ==========================================

class LowStockView(APIView):

    permission_classes = [AllowAny]

    def get(self, request):

        products = Product.objects.filter(
            current_stock__lt=50
        )

        data = []

        for product in products:

            data.append({
                "name": product.name,
                "stock": product.current_stock
            })

        return Response(data)


# ==========================================
# Monthly Sales Chart
# ==========================================

class MonthlySalesView(APIView):

    permission_classes = [AllowAny]

    def get(self, request):

        sales = Sale.objects.all()

        months = {
            "Jan": 0,
            "Feb": 0,
            "Mar": 0,
            "Apr": 0,
            "May": 0,
            "Jun": 0,
            "Jul": 0,
            "Aug": 0,
            "Sep": 0,
            "Oct": 0,
            "Nov": 0,
            "Dec": 0,
        }

        for sale in sales:

            month = sale.sale_date.strftime("%b")

            months[month] += float(
                sale.grand_total
            )

        result = []

        for month, amount in months.items():

            result.append({
                "month": month,
                "sales": amount
            })

        return Response(result)