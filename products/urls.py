from django.urls import path

from .views import product_detail, product_list

urlpatterns = [
    path("", product_list, name="product-list"),
    path("products/<slug:slug>/", product_detail, name="product-detail"),
]
