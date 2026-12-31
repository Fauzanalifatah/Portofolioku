from pathlib import Path
from uuid import uuid4

from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver

from .storage import PortfolioAssetStorage

FOLDER_PATHS = {
    "portfolio": "site/portfolio",
    "blog": "site/blog",
    "event": "site/articles",
    "background": "site/background",
    "profile": "site/profile",
    "education": "site/education",
}


def asset_upload_path(instance, filename):
    suffix = Path(filename).suffix.lower()
    return f"{FOLDER_PATHS[instance.folder]}/{uuid4().hex}{suffix}"


def _unique_path(prefix, filename):
    suffix = Path(filename).suffix.lower()
    return f"{prefix}/{uuid4().hex}{suffix}"


def cv_upload_path(instance, filename):
    return _unique_path("site/profile/cv", filename)


def profile_image_upload_path(instance, filename):
    return _unique_path("site/profile", filename)


def education_logo_upload_path(instance, filename):
    return _unique_path("site/education", filename)


def portfolio_image_upload_path(instance, filename):
    return _unique_path("site/portfolio", filename)


def blog_image_upload_path(instance, filename):
    return _unique_path("site/blog", filename)


class ManagedAsset(models.Model):
    FOLDER_CHOICES = [
        ("portfolio", "Portofolio"),
        ("blog", "Blog"),
        ("event", "Kegiatan"),
        ("background", "Latar belakang"),
        ("profile", "Profil"),
        ("education", "Pendidikan"),
    ]

    title = models.CharField("Nama aset", max_length=120)
    folder = models.CharField("Folder", max_length=20, choices=FOLDER_CHOICES)
    image = models.ImageField(
        "Gambar",
        upload_to=asset_upload_path,
        storage=PortfolioAssetStorage(),
    )
    uploaded_at = models.DateTimeField("Diunggah pada", auto_now_add=True)

    class Meta:
        ordering = ("-uploaded_at",)
        verbose_name = "Aset gambar"
        verbose_name_plural = "Aset gambar"

    def __str__(self):
        return self.title


@receiver(post_delete, sender=ManagedAsset)
def delete_asset_file(sender, instance, **kwargs):
    if instance.image:
        instance.image.delete(save=False)


class NavigationItem(models.Model):
    SECTION_CHOICES = [
        ("home", "Beranda"),
        ("about", "Tentang"),
        ("skills-education", "Keterampilan"),
        ("portfolio", "Proyek"),
        ("blog", "Blog"),
        ("contact", "Kontak"),
    ]

    label = models.CharField("Nama menu", max_length=40)
    section = models.CharField(
        "Bagian situs",
        max_length=24,
        choices=SECTION_CHOICES,
        unique=True,
    )
    position = models.PositiveSmallIntegerField("Urutan", default=1)
    is_visible = models.BooleanField("Tampilkan di situs", default=True)

    class Meta:
        ordering = ("position", "pk")
        verbose_name = "Item menu situs"
        verbose_name_plural = "Item menu situs"

    def __str__(self):
        return self.label


class SiteProfile(models.Model):
    brand_name = models.CharField("Nama brand", max_length=24, default="FA.")
    hero_eyebrow = models.CharField("Teks pembuka", max_length=60, default="Halo, Saya")
    hero_first_name = models.CharField("Nama depan", max_length=80, default="Muhammad")
    hero_last_name = models.CharField("Nama belakang", max_length=120, default="Fauzan Ali Fatah")
    hero_badge_program = models.CharField(
        "Badge program studi", max_length=100, default="Mahasiswa S1 Bisnis Digital"
    )
    hero_badge_institution = models.CharField(
        "Badge kampus", max_length=120, default="Universitas Negeri Makassar (UNM)"
    )
    hero_bio = models.TextField(
        "Deskripsi singkat hero",
        default=(
            "Tertarik pada pengembangan solusi digital, analisis data, serta inovasi "
            "bisnis berbasis teknologi. Saya senang mewujudkan ide menjadi proyek yang "
            "solutif dan berdampak."
        ),
    )
    hero_cta_label = models.CharField("Teks tombol utama", max_length=40, default="Lihat Portofolio")
    cv_button_label = models.CharField("Teks tombol CV", max_length=40, default="Unduh CV")
    contact_email = models.EmailField("Email CTA Hubungi Saya", default="fauzanalifatah0@gmail.com")
    cv_file = models.FileField(
        "File CV (PDF/DOCX)",
        upload_to=cv_upload_path,
        storage=PortfolioAssetStorage(),
        blank=True,
        null=True,
    )
    hero_portrait = models.ImageField(
        "Foto profil hero (PNG transparan)",
        upload_to=profile_image_upload_path,
        storage=PortfolioAssetStorage(),
        blank=True,
        null=True,
    )

    about_kicker = models.CharField("Kicker tentang", max_length=60, default="Mengenal Lebih Dekat")
    about_title = models.CharField("Judul bagian tentang", max_length=80, default="Tentang Saya")
    about_heading = models.CharField(
        "Subjudul tentang", max_length=160, default="Ayoo Kenal Lebih Dekat Guyss...!!!"
    )
    about_body = models.TextField(
        "Cerita tentang saya",
        default=(
            "Lahir di Bone, tumbuh di Pulau Buru, Ambon. Dari SD Negeri 1 Buru hingga MTs "
            "Al-Hilaal Namlea, saya belajar bahwa pondasi agama adalah tiang kokoh kehidupan. "
            "SMA Negeri 1 Namlea membuka mata saya pada dunia teknologi dan desain yang kini "
            "saya tekuni di S1 Bisnis Digital, Universitas Negeri Makassar.\n\n"
            'Dari SNBP hingga kampus impian, perjalanan ini mengajarkan: "Keep learning, '
            'keep growing - knowledge is the only wealth that multiplies when shared."\n\n'
            "Setiap foto memiliki cerita, setiap kenangan memiliki makna. Terima kasih telah "
            "mengunjungi ruang pribadi saya."
        ),
    )
    about_image = models.ImageField(
        "Foto bagian tentang",
        upload_to=profile_image_upload_path,
        storage=PortfolioAssetStorage(),
        blank=True,
        null=True,
    )

    instagram_url = models.URLField(
        "Instagram", blank=True, default="https://www.instagram.com/fauzanalifatah_/"
    )
    github_url = models.URLField("GitHub", blank=True, default="https://github.com/Fauzanalifatah")
    tiktok_url = models.URLField("TikTok", blank=True, default="https://www.tiktok.com/@tezuganz")
    linkedin_url = models.URLField(
        "LinkedIn", blank=True, default="https://www.linkedin.com/in/m-fauzan-ali-fatah-b330b5379/"
    )
    footer_text = models.CharField(
        "Teks footer",
        max_length=160,
        default="© 2026 Muhammad Fauzan Ali Fatah. Semua hak dilindungi.",
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Pengaturan situs & CV"
        verbose_name_plural = "Pengaturan situs & CV"

    def __str__(self):
        return f"{self.hero_first_name} {self.hero_last_name}".strip()

    @classmethod
    def load(cls):
        obj, _created = cls.objects.get_or_create(pk=1)
        return obj

    def about_paragraphs(self):
        return [p.strip() for p in self.about_body.split("\n\n") if p.strip()]


class HeroHighlight(models.Model):
    title = models.CharField("Judul keahlian", max_length=60)
    subtitle = models.CharField("Deskripsi singkat", max_length=120)
    icon_class = models.CharField("Kelas ikon FontAwesome", max_length=60, default="fas fa-code")
    target_section = models.CharField("Tujuan tautan", max_length=40, default="#skills-education")
    position = models.PositiveSmallIntegerField("Urutan", default=1)

    class Meta:
        ordering = ("position", "pk")
        verbose_name = "Kartu keahlian hero"
        verbose_name_plural = "Kartu keahlian hero"

    def __str__(self):
        return self.title


class SkillItem(models.Model):
    KIND_CHOICES = [
        ("core", "Kartu Ikon Utama"),
        ("tag", "Tag Fokus Tambahan"),
    ]

    name = models.CharField("Nama keterampilan", max_length=60)
    kind = models.CharField("Tipe tampilan", max_length=12, choices=KIND_CHOICES, default="core")
    icon_class = models.CharField("Kelas ikon FontAwesome", max_length=60, default="fas fa-code")
    icon_color = models.CharField("Warna ikon (hex)", max_length=20, blank=True, default="#E5A00D")
    position = models.PositiveSmallIntegerField("Urutan", default=1)

    class Meta:
        ordering = ("kind", "position", "pk")
        verbose_name = "Keterampilan"
        verbose_name_plural = "Keterampilan"

    def __str__(self):
        return self.name


class EducationItem(models.Model):
    period = models.CharField("Tahun / Periode", max_length=40)
    institution = models.CharField("Nama institusi", max_length=120)
    program = models.CharField("Jurusan / Program", max_length=120, blank=True)
    logo = models.ImageField(
        "Logo institusi",
        upload_to=education_logo_upload_path,
        storage=PortfolioAssetStorage(),
        blank=True,
        null=True,
    )
    fallback_logo_path = models.CharField("Path logo bawaan", max_length=200, blank=True)
    position = models.PositiveSmallIntegerField("Urutan", default=1)

    class Meta:
        ordering = ("position", "pk")
        verbose_name = "Riwayat pendidikan"
        verbose_name_plural = "Riwayat pendidikan"

    def __str__(self):
        return self.institution

    def get_logo_url(self):
        if self.logo:
            return self.logo.url
        return self.fallback_logo_path


@receiver(post_delete, sender=EducationItem)
def delete_education_logo(sender, instance, **kwargs):
    if instance.logo:
        instance.logo.delete(save=False)


class PortfolioItem(models.Model):
    CATEGORY_CHOICES = [
        ("web", "Portofolio"),
        ("penghargaan", "Pencapaian & Galeri"),
    ]

    title = models.CharField("Judul proyek / pencapaian", max_length=180)
    category = models.CharField("Kategori", max_length=24, choices=CATEGORY_CHOICES, default="web")
    badge = models.CharField("Label badge", max_length=40, default="WEB DESIGN")
    date_label = models.CharField("Tanggal", max_length=50)
    image = models.ImageField(
        "Gambar utama",
        upload_to=portfolio_image_upload_path,
        storage=PortfolioAssetStorage(),
        blank=True,
        null=True,
    )
    fallback_image_path = models.CharField("Path gambar bawaan", max_length=200, blank=True)
    detail_content = models.TextField("Deskripsi lengkap (tampil di modal)")
    project_url = models.URLField("Tautan proyek (opsional)", blank=True)
    position = models.PositiveSmallIntegerField("Urutan", default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("position", "pk")
        verbose_name = "Proyek & Pencapaian"
        verbose_name_plural = "Proyek & Pencapaian"

    def __str__(self):
        return self.title

    def get_image_url(self):
        if self.image:
            return self.image.url
        return self.fallback_image_path

    def detail_html(self):
        if "<p" in self.detail_content or "<div" in self.detail_content:
            return self.detail_content
        paragraphs = [p.strip() for p in self.detail_content.splitlines() if p.strip()]
        return "".join(f"<p>{p}</p>" for p in paragraphs)


@receiver(post_delete, sender=PortfolioItem)
def delete_portfolio_image(sender, instance, **kwargs):
    if instance.image:
        instance.image.delete(save=False)


class BlogPost(models.Model):
    title = models.CharField("Judul artikel", max_length=200)
    excerpt = models.TextField("Ringkasan artikel")
    published_label = models.CharField("Tanggal terbit", max_length=50)
    external_url = models.URLField("Tautan artikel")
    image = models.ImageField(
        "Gambar sampul",
        upload_to=blog_image_upload_path,
        storage=PortfolioAssetStorage(),
        blank=True,
        null=True,
    )
    fallback_image_path = models.CharField("Path gambar bawaan", max_length=200, blank=True)
    position = models.PositiveSmallIntegerField("Urutan", default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("position", "pk")
        verbose_name = "Artikel blog"
        verbose_name_plural = "Artikel blog"

    def __str__(self):
        return self.title

    def get_image_url(self):
        if self.image:
            return self.image.url
        return self.fallback_image_path


@receiver(post_delete, sender=BlogPost)
def delete_blog_image(sender, instance, **kwargs):
    if instance.image:
        instance.image.delete(save=False)
