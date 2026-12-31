from django.db import migrations, models


DEFAULT_MENU_ITEMS = [
    {"label": "Beranda", "section": "home", "position": 1},
    {"label": "Tentang", "section": "about", "position": 2},
    {"label": "Skills", "section": "skills-education", "position": 3},
    {"label": "Kenangan", "section": "portfolio", "position": 4},
    {"label": "Blog", "section": "blog", "position": 5},
    {"label": "Kontak", "section": "contact", "position": 6},
]


def create_default_menu(apps, schema_editor):
    NavigationItem = apps.get_model("assets", "NavigationItem")
    NavigationItem.objects.using(schema_editor.connection.alias).bulk_create(
        [NavigationItem(**item) for item in DEFAULT_MENU_ITEMS]
    )


class Migration(migrations.Migration):
    dependencies = [("assets", "0001_initial")]

    operations = [
        migrations.CreateModel(
            name="NavigationItem",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("label", models.CharField(max_length=40, verbose_name="Nama menu")),
                (
                    "section",
                    models.CharField(
                        choices=[
                            ("home", "Beranda"),
                            ("about", "Tentang"),
                            ("skills-education", "Skills"),
                            ("portfolio", "Kenangan"),
                            ("blog", "Blog"),
                            ("contact", "Kontak"),
                        ],
                        max_length=24,
                        unique=True,
                        verbose_name="Bagian situs",
                    ),
                ),
                (
                    "position",
                    models.PositiveSmallIntegerField(default=1, verbose_name="Urutan"),
                ),
                (
                    "is_visible",
                    models.BooleanField(default=True, verbose_name="Tampilkan di situs"),
                ),
            ],
            options={
                "verbose_name": "Item menu situs",
                "verbose_name_plural": "Item menu situs",
                "ordering": ("position", "pk"),
            },
        ),
        migrations.RunPython(create_default_menu, migrations.RunPython.noop),
    ]
