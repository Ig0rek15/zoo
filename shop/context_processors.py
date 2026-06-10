from django.db import OperationalError, ProgrammingError
from django.db.models import Sum


def cart_items_count(request):
    if not request.user.is_authenticated:
        return {"cart_items_count": 0}

    try:
        from .models import CartItem

        count = (
            CartItem.objects.filter(user=request.user)
            .aggregate(total=Sum("quantity"))
            .get("total")
            or 0
        )
    except (ProgrammingError, OperationalError):
        count = 0

    return {"cart_items_count": count}
