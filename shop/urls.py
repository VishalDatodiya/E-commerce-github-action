from django.urls import path
from .views import (
    CategoryView, CategoryDetailView,
    ProductView, ProductDetailView,
    OrderItemView, OrderItemDetailView,
)

urlpatterns = [
    # Category endpoints
    path("categories/", CategoryView.as_view(), name="category-list"),
    path("categories/<int:id>/", CategoryDetailView.as_view(), name="category-detail"),

    # Product endpoints
    path("products/", ProductView.as_view(), name="product-list"),
    path("products/<int:id>/", ProductDetailView.as_view(), name="product-detail"),

    # OrderItem endpoints
    path("orders/", OrderItemView.as_view(), name="order-list"),
    path("orders/<int:id>/", OrderItemDetailView.as_view(), name="order-detail"),
]
