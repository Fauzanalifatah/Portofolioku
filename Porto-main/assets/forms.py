from pathlib import Path

from django import forms

from .models import (
    BlogPost,
    EducationItem,
    HeroHighlight,
    ManagedAsset,
    NavigationItem,
    PortfolioItem,
    SiteProfile,
    SkillItem,
)

ALLOWED_CV_EXTENSIONS = {".pdf", ".doc", ".docx"}


def _validate_image_size(image, max_mb=5):
    if image and image.size > max_mb * 1024 * 1024:
        raise forms.ValidationError(f"Ukuran gambar maksimal {max_mb} MB.")
    return image


class ManagedAssetForm(forms.ModelForm):
    class Meta:
        model = ManagedAsset
        fields = ("title", "folder", "image")
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Contoh: Momen kompetisi 2025"}),
        }

    def clean_image(self):
        return _validate_image_size(self.cleaned_data["image"])


class NavigationItemForm(forms.ModelForm):
    class Meta:
        model = NavigationItem
        fields = ("label", "section", "position", "is_visible")
        widgets = {
            "label": forms.TextInput(attrs={"class": "menu-input"}),
            "section": forms.Select(attrs={"class": "menu-select"}),
            "position": forms.NumberInput(
                attrs={"class": "menu-order", "min": 1, "inputmode": "numeric"}
            ),
            "is_visible": forms.CheckboxInput(attrs={"class": "menu-checkbox"}),
        }


class HeroCvForm(forms.ModelForm):
    class Meta:
        model = SiteProfile
        fields = (
            "brand_name",
            "hero_eyebrow",
            "hero_first_name",
            "hero_last_name",
            "hero_badge_program",
            "hero_badge_institution",
            "hero_bio",
            "hero_cta_label",
            "cv_button_label",
            "contact_email",
            "cv_file",
            "hero_portrait",
        )
        widgets = {
            "hero_bio": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_cv_file(self):
        cv = self.cleaned_data.get("cv_file")
        if not cv:
            return cv
        suffix = Path(cv.name).suffix.lower()
        if suffix not in ALLOWED_CV_EXTENSIONS:
            raise forms.ValidationError("Format CV harus PDF, DOC, atau DOCX.")
        if cv.size > 10 * 1024 * 1024:
            raise forms.ValidationError("Ukuran file CV maksimal 10 MB.")
        return cv

    def clean_hero_portrait(self):
        return _validate_image_size(self.cleaned_data.get("hero_portrait"))


class HeroHighlightForm(forms.ModelForm):
    class Meta:
        model = HeroHighlight
        fields = ("title", "subtitle", "icon_class", "target_section", "position")
        widgets = {
            "title": forms.TextInput(attrs={"class": "menu-input"}),
            "subtitle": forms.TextInput(attrs={"class": "menu-input"}),
            "icon_class": forms.TextInput(attrs={"class": "menu-input", "placeholder": "fas fa-code"}),
            "target_section": forms.TextInput(attrs={"class": "menu-input"}),
            "position": forms.NumberInput(attrs={"class": "menu-order", "min": 1}),
        }


class AboutSocialForm(forms.ModelForm):
    class Meta:
        model = SiteProfile
        fields = (
            "about_kicker",
            "about_title",
            "about_heading",
            "about_body",
            "about_image",
            "instagram_url",
            "github_url",
            "tiktok_url",
            "linkedin_url",
            "footer_text",
        )
        widgets = {
            "about_body": forms.Textarea(
                attrs={"rows": 5, "placeholder": "Pisahkan antar paragraf dengan baris kosong."}
            ),
        }

    def clean_about_image(self):
        return _validate_image_size(self.cleaned_data.get("about_image"))


class SkillItemForm(forms.ModelForm):
    class Meta:
        model = SkillItem
        fields = ("name", "kind", "icon_class", "icon_color", "position")
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Contoh: Python / SQL"}),
            "icon_class": forms.TextInput(attrs={"placeholder": "Contoh: fab fa-python"}),
            "icon_color": forms.TextInput(attrs={"placeholder": "#E5A00D"}),
            "position": forms.NumberInput(attrs={"min": 1}),
        }


class EducationItemForm(forms.ModelForm):
    class Meta:
        model = EducationItem
        fields = ("period", "institution", "program", "logo", "position")
        widgets = {
            "period": forms.TextInput(attrs={"placeholder": "Contoh: 2024 - Sekarang"}),
            "institution": forms.TextInput(attrs={"placeholder": "Contoh: Universitas Negeri Makassar"}),
            "program": forms.TextInput(attrs={"placeholder": "Contoh: S1 - Bisnis Digital"}),
            "position": forms.NumberInput(attrs={"min": 1}),
        }

    def clean_logo(self):
        return _validate_image_size(self.cleaned_data.get("logo"))


class PortfolioItemForm(forms.ModelForm):
    class Meta:
        model = PortfolioItem
        fields = (
            "title",
            "category",
            "badge",
            "date_label",
            "image",
            "detail_content",
            "project_url",
            "position",
        )
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Judul proyek atau pencapaian"}),
            "badge": forms.TextInput(attrs={"placeholder": "WEB DESIGN / PENGHARGAAN"}),
            "date_label": forms.TextInput(attrs={"placeholder": "Contoh: 15 Januari 2026"}),
            "detail_content": forms.Textarea(
                attrs={"rows": 4, "placeholder": "Cerita atau deskripsi lengkap untuk tampilan detail..."}
            ),
            "project_url": forms.URLInput(attrs={"placeholder": "https://... (opsional)"}),
            "position": forms.NumberInput(attrs={"min": 1}),
        }

    def clean_image(self):
        return _validate_image_size(self.cleaned_data.get("image"))


class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ("title", "excerpt", "published_label", "external_url", "image", "position")
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Judul artikel blog"}),
            "excerpt": forms.Textarea(attrs={"rows": 3, "placeholder": "Ringkasan singkat artikel..."}),
            "published_label": forms.TextInput(attrs={"placeholder": "Contoh: 20 September 2025"}),
            "external_url": forms.URLInput(attrs={"placeholder": "https://..."}),
            "position": forms.NumberInput(attrs={"min": 1}),
        }

    def clean_image(self):
        return _validate_image_size(self.cleaned_data.get("image"))
