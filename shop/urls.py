from django.urls import path
from django.contrib.auth import views as auth_views

from .views import (
    add_to_cart,
    cart_detail,
    catalog,
    index,
    product_detail,
    register,
    remove_from_cart,
    update_cart_item,
)

app_name = "shop"

urlpatterns = [
    path("", index, name="index"),
    path("catalog/", catalog, name="catalog"),
    path("product/<int:id>/", product_detail, name="product_detail"),
    path("accounts/register/", register, name="register"),
    path(
        "accounts/login/",
        auth_views.LoginView.as_view(template_name="registration/login.html"),
        name="login",
    ),
    path("accounts/logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("cart/", cart_detail, name="cart"),
    path("cart/add/<int:product_id>/", add_to_cart, name="add_to_cart"),
    path("cart/item/<int:item_id>/update/", update_cart_item, name="update_cart_item"),
    path("cart/item/<int:item_id>/remove/", remove_from_cart, name="remove_from_cart"),
]
