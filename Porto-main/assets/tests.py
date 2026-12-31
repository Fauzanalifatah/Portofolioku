from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.files.storage import FileSystemStorage
from django.http import Http404
from django.test import TestCase, override_settings
from PIL import Image

from .models import ManagedAsset, NavigationItem
from .views import _safe_file


class SafeFileTests(TestCase):
    def test_only_returns_files_inside_the_requested_root(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            (root / "image.png").write_bytes(b"image")

            self.assertEqual(_safe_file(root, "image.png"), root / "image.png")
            with self.assertRaises(Http404):
                _safe_file(root, "../outside.png")


class DashboardTests(TestCase):
    def setUp(self):
        self.staff = get_user_model().objects.create_user(
            username="dashboard-admin",
            password="a-long-test-password-123",
            is_staff=True,
        )

    def test_dashboard_requires_staff_login(self):
        response = self.client.get("/dashboard/")
        self.assertRedirects(response, "/accounts/login/?next=/dashboard/")

    def test_dashboard_updates_the_public_navigation(self):
        self.client.force_login(self.staff)
        response = self.client.get("/dashboard/")
        self.assertContains(response, "Menu situs")

        menu_items = list(NavigationItem.objects.order_by("position", "pk"))
        post_data = {
            "action": "save_navigation",
            "navigation-TOTAL_FORMS": str(len(menu_items)),
            "navigation-INITIAL_FORMS": str(len(menu_items)),
            "navigation-MIN_NUM_FORMS": "0",
            "navigation-MAX_NUM_FORMS": "1000",
        }
        for index, item in enumerate(menu_items):
            post_data.update(
                {
                    f"navigation-{index}-id": str(item.pk),
                    f"navigation-{index}-label": (
                        "Awal" if item.section == "home" else item.label
                    ),
                    f"navigation-{index}-section": item.section,
                    f"navigation-{index}-position": str(
                        6 if item.section == "home" else item.position
                    ),
                }
            )
            if item.section != "blog":
                post_data[f"navigation-{index}-is_visible"] = "on"

        response = self.client.post("/dashboard/", post_data)
        self.assertRedirects(response, "/dashboard/")
        homepage = self.client.get("/")
        self.assertContains(homepage, 'href="#home" class="nav-link">Awal</a>')
        self.assertNotContains(homepage, ">Blog</a>")
        visible_links = [
            homepage.content.index(f'href="#{section}" class="nav-link"'.encode())
            for section in ("about", "skills-education", "portfolio", "contact")
        ]
        self.assertEqual(visible_links, sorted(visible_links))

        visitor = get_user_model().objects.create_user(
            username="visitor", password="a-long-test-password-123"
        )
        self.client.force_login(visitor)
        response = self.client.get("/dashboard/")
        self.assertRedirects(response, "/accounts/login/?next=/dashboard/")

    def test_staff_can_upload_and_delete_an_asset(self):
        self.client.force_login(self.staff)
        temporary_directory = TemporaryDirectory()
        self.addCleanup(temporary_directory.cleanup)
        with override_settings(MEDIA_ROOT=temporary_directory.name):
            image_field = ManagedAsset._meta.get_field("image")
            original_storage = image_field.storage
            image_field.storage = FileSystemStorage(
                location=temporary_directory.name,
                base_url="/media/",
            )
            try:
                image_bytes = BytesIO()
                Image.new("RGB", (2, 2), color="navy").save(image_bytes, format="PNG")
                image = SimpleUploadedFile(
                    "moment.png", image_bytes.getvalue(), content_type="image/png"
                )

                response = self.client.post(
                    "/dashboard/",
                    {
                        "title": "Kenangan lomba",
                        "folder": "portfolio",
                        "image": image,
                    },
                )
                self.assertRedirects(response, "/dashboard/")
                asset = ManagedAsset.objects.get(title="Kenangan lomba")
                asset_path = Path(temporary_directory.name) / asset.image.name
                self.assertTrue(asset.image.name.startswith("site/portfolio/"))
                self.assertTrue(asset_path.is_file())
                self.assertEqual(self.client.get(asset.image.url).status_code, 200)

                response = self.client.post(f"/dashboard/aset/{asset.pk}/hapus/")
                self.assertRedirects(response, "/dashboard/")
                self.assertFalse(asset_path.exists())
            finally:
                image_field.storage = original_storage
