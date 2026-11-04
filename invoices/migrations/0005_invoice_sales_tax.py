# Generated for optional percentage-based invoice sales tax.
from decimal import Decimal
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("invoices", "0004_payment"),
    ]

    operations = [
        migrations.AddField(
            model_name="invoice",
            name="sales_tax_enabled",
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name="invoice",
            name="sales_tax_rate",
            field=models.DecimalField(
                decimal_places=2,
                default=Decimal("0.00"),
                max_digits=5,
            ),
        ),
    ]
