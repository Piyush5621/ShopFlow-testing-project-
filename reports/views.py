from django.shortcuts import render

# Create your views here.
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .services import (
    calculate_revenue,
    list_low_stock_products,
    list_product_sales,
    pending_order_count,
    total_order_count,
)


@login_required
def reports_dashboard(request):
    context = {
        "total_orders": total_order_count(),
        "revenue": calculate_revenue(),
        "pending_orders": pending_order_count(),
        "product_sales": list_product_sales(),
        "low_stock": list_low_stock_products(),
    }
    return render(request, "reports/dashboard.html", context)
