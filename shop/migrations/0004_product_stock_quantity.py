from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("shop", "0003_alter_product_image")]

    operations = [
        migrations.AddField(
            model_name="product",
            name="stock_quantity",
            field=models.PositiveIntegerField(default=0, verbose_name="Остаток"),
        ),
    ]
