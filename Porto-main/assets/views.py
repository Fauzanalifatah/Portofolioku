import mimetypes
from pathlib import Path

from django.conf import settings
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.core.paginator import Paginator
from django.db import transaction
from django.forms import modelformset_factory
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from .forms import (
    AboutSocialForm,
    BlogPostForm,
    EducationItemForm,
    HeroCvForm,
    HeroHighlightForm,
    ManagedAssetForm,
    NavigationItemForm,
    PortfolioItemForm,
    SkillItemForm,
)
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

SITE_MEDIA_FOLDERS = [
    ("blog", "Blog"),
    ("profile", "Profil"),
    ("articles", "Artikel"),
    ("background", "Latar belakang"),
    ("education", "Pendidikan"),
    ("music", "Musik"),
    ("portfolio", "Portofolio"),
]


def _redirect_dashboard(anchor=""):
    url = reverse("dashboard")
    return redirect(f"{url}#{anchor}" if anchor else url)


def _replace_old_file(old_file, new_file):
    if old_file and new_file and old_file.name != new_file.name:
        old_file.delete(save=False)


def homepage(request):
    site_profile = SiteProfile.load()
    portfolios = list(PortfolioItem.objects.all())
    portfolio_modal_data = {
        str(item.pk): {
            "badge": item.badge,
            "image": item.get_image_url(),
            "title": item.title,
            "date": item.date_label,
            "content": item.detail_html(),
            "url": item.project_url,
        }
        for item in portfolios
    }
    context = {
        "navigation_items": NavigationItem.objects.filter(is_visible=True),
        "site_profile": site_profile,
        "highlights": HeroHighlight.objects.all(),
        "core_skills": SkillItem.objects.filter(kind="core"),
        "focus_tags": SkillItem.objects.filter(kind="tag"),
        "educations": EducationItem.objects.all(),
        "portfolios": portfolios,
        "portfolio_modal_data": portfolio_modal_data,
        "blogs": BlogPost.objects.all(),
    }
    return render(request, "portfolio/index.html", context)


def _safe_file(root, requested_path):
    path = Path(requested_path)
    if path.is_absolute() or any(part in {".", ".."} for part in path.parts):
        raise Http404

    root = Path(root).resolve()
    candidate = (root / path).resolve()
    try:
        candidate.relative_to(root)
    except ValueError as error:
        raise Http404 from error
    if not candidate.is_file():
        raise Http404
    return candidate


def _file_response(file_path):
    content_type = mimetypes.guess_type(file_path.name)[0] or "application/octet-stream"
    response = FileResponse(file_path.open("rb"), content_type=content_type)
    response["X-Content-Type-Options"] = "nosniff"
    return response


def site_media_asset(request, folder, path):
    if folder not in {name for name, _label in SITE_MEDIA_FOLDERS}:
        raise Http404

    media_root = Path(settings.MEDIA_ROOT)
    return _file_response(_safe_file(media_root / "site" / folder, path))


def _get_edit_instance(model_cls, param_name, request):
    raw_id = request.GET.get(param_name) or request.POST.get("item_id")
    if raw_id and str(raw_id).isdigit():
        return model_cls.objects.filter(pk=int(raw_id)).first()
    return None


@staff_member_required(login_url=settings.LOGIN_URL)
def dashboard(request):
    site_profile = SiteProfile.load()

    NavigationFormSet = modelformset_factory(
        NavigationItem,
        form=NavigationItemForm,
        extra=0,
        can_delete=False,
    )
    HighlightFormSet = modelformset_factory(
        HeroHighlight,
        form=HeroHighlightForm,
        extra=0,
        can_delete=False,
    )

    editing_skill = _get_edit_instance(SkillItem, "edit_skill", request)
    editing_edu = _get_edit_instance(EducationItem, "edit_edu", request)
    editing_portfolio = _get_edit_instance(PortfolioItem, "edit_portfolio", request)
    editing_blog = _get_edit_instance(BlogPost, "edit_blog", request)

    form = ManagedAssetForm()
    hero_cv_form = HeroCvForm(instance=site_profile, prefix="hero")
    about_social_form = AboutSocialForm(instance=site_profile, prefix="about")
    skill_form = SkillItemForm(instance=editing_skill, prefix="skill")
    edu_form = EducationItemForm(instance=editing_edu, prefix="edu")
    portfolio_form = PortfolioItemForm(instance=editing_portfolio, prefix="portfolio")
    blog_form = BlogPostForm(instance=editing_blog, prefix="blog")
    navigation_formset = NavigationFormSet(
        queryset=NavigationItem.objects.all(),
        prefix="navigation",
    )
    highlight_formset = HighlightFormSet(
        queryset=HeroHighlight.objects.all(),
        prefix="highlights",
    )

    if request.method == "POST":
        action = request.POST.get("action", "upload_asset")

        if action == "save_navigation":
            navigation_formset = NavigationFormSet(
                request.POST,
                queryset=NavigationItem.objects.all(),
                prefix="navigation",
            )
            if navigation_formset.is_valid():
                with transaction.atomic():
                    navigation_formset.save()
                messages.success(request, "Menu situs berhasil diperbarui.")
                return _redirect_dashboard("navigation")

        elif action == "save_hero_cv":
            old_cv = site_profile.cv_file
            old_portrait = site_profile.hero_portrait
            hero_cv_form = HeroCvForm(
                request.POST, request.FILES, instance=site_profile, prefix="hero"
            )
            if hero_cv_form.is_valid():
                saved = hero_cv_form.save()
                if "hero-cv_file" in request.FILES:
                    _replace_old_file(old_cv, saved.cv_file)
                if "hero-hero_portrait" in request.FILES:
                    _replace_old_file(old_portrait, saved.hero_portrait)
                messages.success(request, "Beranda dan pengaturan CV berhasil disimpan.")
                return _redirect_dashboard("beranda-cv")

        elif action == "delete_cv":
            if site_profile.cv_file:
                site_profile.cv_file.delete(save=False)
                site_profile.cv_file = None
                site_profile.save(update_fields=["cv_file"])
                messages.success(request, "File CV dihapus. Tombol Unduh CV kembali menampilkan ringkasan CV.")
            return _redirect_dashboard("beranda-cv")

        elif action == "delete_hero_portrait":
            if site_profile.hero_portrait:
                site_profile.hero_portrait.delete(save=False)
                site_profile.hero_portrait = None
                site_profile.save(update_fields=["hero_portrait"])
                messages.success(request, "Foto hero dikembalikan ke gambar bawaan.")
            return _redirect_dashboard("beranda-cv")

        elif action == "save_highlights":
            highlight_formset = HighlightFormSet(
                request.POST,
                queryset=HeroHighlight.objects.all(),
                prefix="highlights",
            )
            if highlight_formset.is_valid():
                with transaction.atomic():
                    highlight_formset.save()
                messages.success(request, "Kartu keahlian di Beranda berhasil diperbarui.")
                return _redirect_dashboard("beranda-cv")

        elif action == "save_about":
            old_about_img = site_profile.about_image
            about_social_form = AboutSocialForm(
                request.POST, request.FILES, instance=site_profile, prefix="about"
            )
            if about_social_form.is_valid():
                saved = about_social_form.save()
                if "about-about_image" in request.FILES:
                    _replace_old_file(old_about_img, saved.about_image)
                messages.success(request, "Bagian Tentang Saya & Sosial Media berhasil diperbarui.")
                return _redirect_dashboard("tentang")

        elif action == "save_skill":
            skill_form = SkillItemForm(request.POST, instance=editing_skill, prefix="skill")
            if skill_form.is_valid():
                skill_form.save()
                messages.success(request, "Data keterampilan berhasil disimpan.")
                return _redirect_dashboard("skills-edu")

        elif action == "delete_skill":
            skill = get_object_or_404(SkillItem, pk=request.POST.get("item_id"))
            skill.delete()
            messages.success(request, f'Keterampilan "{skill.name}" berhasil dihapus.')
            return _redirect_dashboard("skills-edu")

        elif action == "save_education":
            old_logo = editing_edu.logo if editing_edu else None
            edu_form = EducationItemForm(
                request.POST, request.FILES, instance=editing_edu, prefix="edu"
            )
            if edu_form.is_valid():
                saved = edu_form.save()
                if old_logo and "edu-logo" in request.FILES:
                    _replace_old_file(old_logo, saved.logo)
                messages.success(request, "Riwayat pendidikan berhasil disimpan.")
                return _redirect_dashboard("skills-edu")

        elif action == "delete_education":
            edu = get_object_or_404(EducationItem, pk=request.POST.get("item_id"))
            edu.delete()
            messages.success(request, f'Pendidikan "{edu.institution}" berhasil dihapus.')
            return _redirect_dashboard("skills-edu")

        elif action == "save_portfolio":
            old_img = editing_portfolio.image if editing_portfolio else None
            portfolio_form = PortfolioItemForm(
                request.POST, request.FILES, instance=editing_portfolio, prefix="portfolio"
            )
            if portfolio_form.is_valid():
                saved = portfolio_form.save()
                if old_img and "portfolio-image" in request.FILES:
                    _replace_old_file(old_img, saved.image)
                messages.success(request, "Proyek / pencapaian berhasil disimpan.")
                return _redirect_dashboard("proyek")

        elif action == "delete_portfolio":
            item = get_object_or_404(PortfolioItem, pk=request.POST.get("item_id"))
            item.delete()
            messages.success(request, f'Item "{item.title}" berhasil dihapus.')
            return _redirect_dashboard("proyek")

        elif action == "save_blog":
            old_img = editing_blog.image if editing_blog else None
            blog_form = BlogPostForm(
                request.POST, request.FILES, instance=editing_blog, prefix="blog"
            )
            if blog_form.is_valid():
                saved = blog_form.save()
                if old_img and "blog-image" in request.FILES:
                    _replace_old_file(old_img, saved.image)
                messages.success(request, "Artikel blog berhasil disimpan.")
                return _redirect_dashboard("blog-admin")

        elif action == "delete_blog":
            post = get_object_or_404(BlogPost, pk=request.POST.get("item_id"))
            post.delete()
            messages.success(request, f'Artikel "{post.title}" berhasil dihapus.')
            return _redirect_dashboard("blog-admin")

        else:
            form = ManagedAssetForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(
                    request, "Gambar berhasil diunggah ke perpustakaan aset."
                )
                return _redirect_dashboard("library")

    folders = []
    for folder, label in SITE_MEDIA_FOLDERS:
        folder_path = Path(settings.MEDIA_ROOT) / "site" / folder
        file_count = (
            sum(1 for entry in folder_path.rglob("*") if entry.is_file())
            if folder_path.is_dir()
            else 0
        )
        folders.append({"name": folder, "label": label, "file_count": file_count})

    asset_page = Paginator(ManagedAsset.objects.all(), 12).get_page(request.GET.get("page"))
    context = {
        "site_profile": site_profile,
        "hero_cv_form": hero_cv_form,
        "about_social_form": about_social_form,
        "highlight_formset": highlight_formset,
        "skill_form": skill_form,
        "editing_skill": editing_skill,
        "skills": SkillItem.objects.all(),
        "edu_form": edu_form,
        "editing_edu": editing_edu,
        "educations": EducationItem.objects.all(),
        "portfolio_form": portfolio_form,
        "editing_portfolio": editing_portfolio,
        "portfolios": PortfolioItem.objects.all(),
        "blog_form": blog_form,
        "editing_blog": editing_blog,
        "blogs": BlogPost.objects.all(),
        "form": form,
        "navigation_formset": navigation_formset,
        "folders": folders,
        "visible_navigation_count": NavigationItem.objects.filter(
            is_visible=True
        ).count(),
        "asset_page": asset_page,
        "managed_asset_count": ManagedAsset.objects.count(),
        "portfolio_file_count": sum(folder["file_count"] for folder in folders),
    }
    return render(request, "assets/dashboard.html", context)


@staff_member_required(login_url=settings.LOGIN_URL)
@require_POST
def delete_asset(request, asset_id):
    asset = get_object_or_404(ManagedAsset, pk=asset_id)
    asset.delete()
    messages.success(request, f'Aset "{asset.title}" berhasil dihapus.')
    return _redirect_dashboard("library")
