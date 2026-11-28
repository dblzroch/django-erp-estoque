"""ERP views."""

from django.db import models
from django.shortcuts import get_object_or_404, render

from .models import Product, PurchaseOrder, StockMovement, Supplier


def dashboard(request):
    """ERP dashboard with low-stock alerts and recent movements."""
    products = Product.objects.filter(is_active=True)
    low_stock = products.filter(stock_quantity__lte=models.F("min_stock"))
    recent_movements = StockMovement.objects.order_by("-created_at")[:10]
    return render(
        request,
        "erp/dashboard.html",
        {
            "products": products,
            "low_stock": low_stock,
            "recent_movements": recent_movements,
        },
    )


def product_list(request):
    """List all products."""
    products = Product.objects.filter(is_active=True)
    return render(request, "erp/product_list.html", {"products": products})


def product_detail(request, product_id):
    """Show a product and its movements."""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    movements = product.movements.all().order_by("-created_at")
    return render(
        request,
        "erp/product_detail.html",
        {"product": product, "movements": movements},
    )


def supplier_list(request):
    """List all suppliers."""
    suppliers = Supplier.objects.filter(is_active=True)
    return render(request, "erp/supplier_list.html", {"suppliers": suppliers})


def purchase_order_list(request):
    """List all purchase orders."""
    orders = PurchaseOrder.objects.all().order_by("-order_date")
    return render(request, "erp/po_list.html", {"orders": orders})
