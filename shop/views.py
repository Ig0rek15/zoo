from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import RegisterForm
from .models import CartItem, Category, Product


def index(request):
    products = Product.objects.filter(available=True).select_related("category")[:6]
    return render(request, "index.html", {"products": products})


def catalog(request):
    categories = Category.objects.all()
    selected_category = request.GET.get("category")
    products = Product.objects.filter(available=True).select_related("category")

    if selected_category and selected_category.isdigit():
        products = products.filter(category_id=int(selected_category))

    context = {
        "products": products,
        "categories": categories,
        "selected_category": selected_category,
    }
    return render(request, "catalog.html", context)


def product_detail(request, id):
    product = get_object_or_404(Product.objects.select_related("category"), pk=id)
    return render(request, "product_detail.html", {"product": product})


def register(request):
    if request.user.is_authenticated:
        return redirect("shop:index")

    form = RegisterForm(request.POST or None)
    next_url = request.POST.get("next") or request.GET.get("next")
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Регистрация прошла успешно.")
        if next_url and url_has_allowed_host_and_scheme(
            next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
        ):
            return redirect(next_url)
        return redirect("shop:index")
    return render(request, "registration/register.html", {"form": form, "next": next_url})


@login_required
def cart_detail(request):
    cart_items = (
        CartItem.objects.filter(user=request.user)
        .select_related("product", "product__category")
        .order_by("-updated_at")
    )
    total_price = sum(item.total_price for item in cart_items)
    return render(
        request,
        "cart.html",
        {
            "cart_items": cart_items,
            "total_price": total_price,
        },
    )


def _parse_quantity(raw_value):
    try:
        quantity = int(raw_value)
    except (TypeError, ValueError):
        return 1
    return max(1, quantity)


@login_required
def add_to_cart(request, product_id):
    if request.method != "POST":
        return redirect("shop:catalog")

    product = get_object_or_404(Product, id=product_id, available=True)
    quantity = _parse_quantity(request.POST.get("quantity", 1))
    if product.stock_quantity <= 0:
        messages.error(request, "Товар закончился.")
        next_url = request.POST.get("next")
        if next_url and url_has_allowed_host_and_scheme(
            next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
        ):
            return redirect(next_url)
        return redirect("shop:catalog")

    cart_item, _ = CartItem.objects.get_or_create(
        user=request.user,
        product=product,
        defaults={"quantity": 0},
    )

    new_quantity = cart_item.quantity + quantity
    if new_quantity > product.stock_quantity:
        messages.error(request, f"Доступно только {product.stock_quantity} шт.")
    else:
        cart_item.quantity = new_quantity
        cart_item.save(update_fields=["quantity", "updated_at"])
        messages.success(request, f"Добавлено в корзину: {product.name}")

    next_url = request.POST.get("next")
    if next_url and url_has_allowed_host_and_scheme(
        next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
    ):
        return redirect(next_url)
    return redirect("shop:catalog")


@login_required
def update_cart_item(request, item_id):
    if request.method != "POST":
        return redirect("shop:cart")

    cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
    quantity_raw = request.POST.get("quantity", "1")

    try:
        quantity = int(quantity_raw)
    except (TypeError, ValueError):
        quantity = cart_item.quantity

    if quantity <= 0:
        cart_item.delete()
        messages.info(request, "Позиция удалена из корзины.")
        return redirect("shop:cart")

    max_available = cart_item.product.stock_quantity
    if quantity > max_available:
        quantity = max_available
        messages.warning(request, f"Количество скорректировано: доступно {max_available} шт.")

    if quantity == 0:
        cart_item.delete()
        messages.info(request, "Товар отсутствует на складе и удален из корзины.")
    else:
        cart_item.quantity = quantity
        cart_item.save(update_fields=["quantity", "updated_at"])
        messages.success(request, "Количество в корзине обновлено.")
    return redirect("shop:cart")


@login_required
def remove_from_cart(request, item_id):
    if request.method == "POST":
        cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
        cart_item.delete()
        messages.info(request, "Товар удален из корзины.")
    return redirect("shop:cart")
