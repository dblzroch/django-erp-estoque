"""Tests for django-erp-estoque."""

from django.test import TestCase
from django.urls import reverse
from erp.models import Product, PurchaseOrder, StockMovement, Supplier


class SupplierModelTests(TestCase):
    def test_supplier_str(self):
        supplier = Supplier.objects.create(name="Supplier A")
        self.assertEqual(str(supplier), "Supplier A")


class ProductModelTests(TestCase):
    def test_product_str(self):
        supplier = Supplier.objects.create(name="Supplier A")
        product = Product.objects.create(
            name="Widget",
            sku="WIDGET-001",
            supplier=supplier,
            stock_quantity=10,
            min_stock=5,
        )
        self.assertEqual(str(product), "Widget")
        self.assertFalse(product.is_low_stock)

    def test_product_low_stock(self):
        supplier = Supplier.objects.create(name="Supplier A")
        product = Product.objects.create(
            name="Widget",
            sku="WIDGET-002",
            supplier=supplier,
            stock_quantity=2,
            min_stock=5,
        )
        self.assertTrue(product.is_low_stock)


class StockMovementModelTests(TestCase):
    def test_stock_movement_str(self):
        supplier = Supplier.objects.create(name="Supplier A")
        product = Product.objects.create(
            name="Widget",
            sku="WIDGET-003",
            supplier=supplier,
        )
        movement = StockMovement.objects.create(
            product=product, movement_type="in", quantity=10
        )
        self.assertIn("Widget", str(movement))


class PurchaseOrderModelTests(TestCase):
    def test_purchase_order_str(self):
        supplier = Supplier.objects.create(name="Supplier A")
        order = PurchaseOrder.objects.create(supplier=supplier)
        self.assertIn("PO #", str(order))


class ERPViewTests(TestCase):
    def test_dashboard(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)

    def test_product_list(self):
        response = self.client.get(reverse("product_list"))
        self.assertEqual(response.status_code, 200)

    def test_supplier_list(self):
        response = self.client.get(reverse("supplier_list"))
        self.assertEqual(response.status_code, 200)

    def test_po_list(self):
        response = self.client.get(reverse("po_list"))
        self.assertEqual(response.status_code, 200)

    def test_product_detail(self):
        supplier = Supplier.objects.create(name="Supplier A")
        product = Product.objects.create(
            name="Widget",
            sku="WIDGET-004",
            supplier=supplier,
        )
        response = self.client.get(reverse("product_detail", args=[product.id]))  # type: ignore[attr-defined]
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Widget")
