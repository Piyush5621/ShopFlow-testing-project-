from django.shortcuts import render

# Create your views here.
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from accounts.permissions import require_order_owner
from common.exceptions import ShopFlowError
from inventory.services import reduce_stock
from products.models import Product

from .models import Order
from .services import cancel_order, get_customer_orders, place_order


@login_required
def order_list(request):
    orders = get_customer_orders(request.user)
    return render(request, "orders/list.html", {"orders": orders})


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order.objects.select_related("customer").prefetch_related("items__product"), pk=order_id)
    if not request.user.is_authenticated:
        raise PermissionDenied("Login required.")
    return render(request, "orders/detail.html", {"order": order})


@login_required
def checkout(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    if request.method == "POST":
        try:
            order = place_order(request.user, product, request.POST.get("quantity"))
            return redirect("order-detail", order_id=order.id)
        except ShopFlowError as exc:
            return render(request, "orders/checkout.html", {"product": product, "error": str(exc)})
    return render(request, "orders/checkout.html", {"product": product})


@login_required
def order_cancel(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    try:
        cancel_order(request.user, order)
    except PermissionDenied:
        raise
    return redirect("order-detail", order_id=order.id)
