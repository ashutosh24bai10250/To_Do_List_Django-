from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name="Task", fields=[
        ("id", models.BigAutoField(primary_key=True, serialize=False, auto_created=True, verbose_name="ID")),
        ("title", models.CharField(max_length=120)),
        ("category", models.CharField(max_length=12, default="Study", choices=[(x,x) for x in ("Study","Work","Personal")])),
        ("priority", models.CharField(max_length=8, default="Medium", choices=[(x,x) for x in ("High","Medium","Low")])),
        ("due", models.DateField(blank=True, null=True)),
        ("notes", models.TextField(blank=True, max_length=1000)),
        ("done", models.BooleanField(default=False)),
    ])]
