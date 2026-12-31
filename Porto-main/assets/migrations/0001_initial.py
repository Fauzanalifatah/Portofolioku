import assets.models
import assets.storage
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="ManagedAsset",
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
                ("title", models.CharField(max_length=120, verbose_name="Nama aset")),
                (
                    "folder",
                    models.CharField(
                        choices=[
                            ("portfolio", "Portofolio"),
                            ("blog", "Blog"),
                            ("event", "Kegiatan"),
                            ("background", "Latar belakang"),
                            ("profile", "Profil"),
                            ("education", "Pendidikan"),
                        ],
                        max_length=20,
                        verbose_name="Folder",
                    ),
                ),
                (
                    "image",
                    models.ImageField(
                        upload_to=assets.models.asset_upload_path,
                        storage=assets.storage.PortfolioAssetStorage(),
                        verbose_name="Gambar",
                    ),
                ),
                (
                    "uploaded_at",
                    models.DateTimeField(
                        auto_now_add=True, verbose_name="Diunggah pada"
                    ),
                ),
            ],
            options={
                "verbose_name": "Aset gambar",
                "verbose_name_plural": "Aset gambar",
                "ordering": ("-uploaded_at",),
            },
        ),
    ]
