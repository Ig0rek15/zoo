from decimal import Decimal

from django.db import migrations


def seed_shop_data(apps, schema_editor):
    Category = apps.get_model("shop", "Category")
    Product = apps.get_model("shop", "Product")

    categories_data = ["Корм", "Игрушки", "Аксессуары"]
    categories = {}
    for name in categories_data:
        category, _ = Category.objects.get_or_create(name=name)
        categories[name] = category

    products_data = [
        {
            "name": "Сухой корм для кошек Premium 2 кг",
            "description": "Сбалансированный корм для взрослых кошек с высоким содержанием белка.",
            "price": Decimal("1290.00"),
            "image": "https://images.unsplash.com/photo-1601758228041-f3b2795255f1?auto=format&fit=crop&w=900&q=80",
            "category": categories["Корм"],
            "available": True,
        },
        {
            "name": "Влажный корм для собак, индейка 400 г",
            "description": "Нежный паштет из индейки для собак всех пород.",
            "price": Decimal("220.00"),
            "image": "https://images.unsplash.com/photo-1583512603806-077998240c7a?auto=format&fit=crop&w=900&q=80",
            "category": categories["Корм"],
            "available": True,
        },
        {
            "name": "Лакомства для щенков, курица 150 г",
            "description": "Мягкие кусочки курицы для поощрения и дрессировки.",
            "price": Decimal("340.00"),
            "image": "https://images.unsplash.com/photo-1548681528-6a5c45b66b42?auto=format&fit=crop&w=900&q=80",
            "category": categories["Корм"],
            "available": True,
        },
        {
            "name": "Мяч-пищалка для собак",
            "description": "Прочный резиновый мяч, который выдерживает активные игры.",
            "price": Decimal("390.00"),
            "image": "https://images.unsplash.com/photo-1601758125946-6ec2ef64daf8?auto=format&fit=crop&w=900&q=80",
            "category": categories["Игрушки"],
            "available": True,
        },
        {
            "name": "Удочка-дразнилка для кошек",
            "description": "Интерактивная игрушка с перьями для активных кошек.",
            "price": Decimal("280.00"),
            "image": "https://images.unsplash.com/photo-1511044568932-338cba0ad803?auto=format&fit=crop&w=900&q=80",
            "category": categories["Игрушки"],
            "available": True,
        },
        {
            "name": "Мягкая игрушка-кость",
            "description": "Плюшевая игрушка для спокойных домашних игр.",
            "price": Decimal("450.00"),
            "image": "https://images.unsplash.com/photo-1561037404-61cd46aa615b?auto=format&fit=crop&w=900&q=80",
            "category": categories["Игрушки"],
            "available": True,
        },
        {
            "name": "Поводок нейлоновый 3 м",
            "description": "Легкий и надежный поводок для ежедневных прогулок.",
            "price": Decimal("760.00"),
            "image": "https://images.unsplash.com/photo-1591946614720-90a587da4a36?auto=format&fit=crop&w=900&q=80",
            "category": categories["Аксессуары"],
            "available": True,
        },
        {
            "name": "Ошейник с мягкой подкладкой",
            "description": "Регулируемый ошейник с комфортной посадкой.",
            "price": Decimal("690.00"),
            "image": "https://images.unsplash.com/photo-1517849845537-4d257902454a?auto=format&fit=crop&w=900&q=80",
            "category": categories["Аксессуары"],
            "available": True,
        },
        {
            "name": "Миска стальная 1 л",
            "description": "Устойчивая стальная миска для воды и корма.",
            "price": Decimal("520.00"),
            "image": "https://images.unsplash.com/photo-1600369672013-688bdeac5dd2?auto=format&fit=crop&w=900&q=80",
            "category": categories["Аксессуары"],
            "available": True,
        },
        {
            "name": "Лежанка для питомца Comfort",
            "description": "Мягкая лежанка с бортиками для комфортного сна.",
            "price": Decimal("2490.00"),
            "image": "https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=900&q=80",
            "category": categories["Аксессуары"],
            "available": True,
        },
    ]

    for product_data in products_data:
        Product.objects.get_or_create(
            name=product_data["name"],
            defaults=product_data,
        )


def reverse_seed_shop_data(apps, schema_editor):
    Product = apps.get_model("shop", "Product")
    Category = apps.get_model("shop", "Category")
    Product.objects.all().delete()
    Category.objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [("shop", "0001_initial")]

    operations = [migrations.RunPython(seed_shop_data, reverse_seed_shop_data)]
