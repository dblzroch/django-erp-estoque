"""ERP URL Configuration"""

from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.dashboard, name="dashboard"),
    path("products/", views.product_list, name="product_list"),
    path("products/<int:product_id>/", views.product_detail, name="product_detail"),
    path("suppliers/", views.supplier_list, name="supplier_list"),
    path("purchase-orders/", views.purchase_order_list, name="po_list"),
]
