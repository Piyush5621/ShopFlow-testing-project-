from django.urls import path

from .views import checkout, order_cancel, order_detail, order_list

urlpatterns = [
    path("", order_list, name="order-list"),
    path("<int:order_id>/", order_detail, name="order-detail"),
    path("<int:order_id>/cancel/", order_cancel, name="order-cancel"),
    path("checkout/<slug:slug>/", checkout, name="checkout"),
]
