# Removes the obsolete Blog model (history 0001-0005 is preserved) and adds ContactMessage.
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("home", "0005_blog_thumbnail_url"),
    ]

    operations = [
        migrations.DeleteModel(name="Blog"),
        migrations.CreateModel(
            name="ContactMessage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100)),
                ("email", models.EmailField(max_length=254)),
                ("subject", models.CharField(max_length=150)),
                ("message", models.TextField(max_length=3000)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("email_sent", models.BooleanField(default=False, editable=False)),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]
