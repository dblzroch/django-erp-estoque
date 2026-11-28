"""ERP admin."""

from django.contrib import admin

from .models import Product, PurchaseOrder, PurchaseOrderItem, StockMovement, Supplier

admin.site.register(Supplier)
admin.site.register(Product)
admin.site.register(StockMovement)
admin.site.register(PurchaseOrder)
admin.site.register(PurchaseOrderItem)
