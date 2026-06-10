from django.db import migrations


def set_demo_stock(apps, schema_editor):
    Product = apps.get_model("shop", "Product")
    Product.objects.filter(stock_quantity=0).update(stock_quantity=10)


def reverse_set_demo_stock(apps, schema_editor):
    Product = apps.get_model("shop", "Product")
    Product.objects.all().update(stock_quantity=0)


class Migration(migrations.Migration):
    dependencies = [("shop", "0005_cartitem")]

    operations = [migrations.RunPython(set_demo_stock, reverse_set_demo_stock)]
