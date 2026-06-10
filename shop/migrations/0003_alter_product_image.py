from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("shop", "0002_seed_data")]

    operations = [
        migrations.AlterField(
            model_name="product",
            name="image",
            field=models.ImageField(blank=True, null=True, upload_to="products/", verbose_name="Изображение"),
        ),
    ]
