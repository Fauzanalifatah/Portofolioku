from django.contrib import admin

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


@admin.register(ManagedAsset)
class ManagedAssetAdmin(admin.ModelAdmin):
    list_display = ("title", "folder", "uploaded_at")
    list_filter = ("folder", "uploaded_at")
    search_fields = ("title",)
    readonly_fields = ("uploaded_at",)


@admin.register(NavigationItem)
class NavigationItemAdmin(admin.ModelAdmin):
    list_display = ("label", "section", "position", "is_visible")
    list_editable = ("position", "is_visible")
    list_filter = ("is_visible",)
    search_fields = ("label",)


@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
    list_display = ("hero_first_name", "hero_last_name", "contact_email", "updated_at")


@admin.register(HeroHighlight)
class HeroHighlightAdmin(admin.ModelAdmin):
    list_display = ("title", "subtitle", "target_section", "position")
    list_editable = ("position",)


@admin.register(SkillItem)
class SkillItemAdmin(admin.ModelAdmin):
    list_display = ("name", "kind", "icon_class", "position")
    list_filter = ("kind",)
    list_editable = ("position",)


@admin.register(EducationItem)
class EducationItemAdmin(admin.ModelAdmin):
    list_display = ("institution", "period", "program", "position")
    list_editable = ("position",)


@admin.register(PortfolioItem)
class PortfolioItemAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "badge", "date_label", "position")
    list_filter = ("category",)
    list_editable = ("position",)
    search_fields = ("title",)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "published_label", "position")
    list_editable = ("position",)
    search_fields = ("title",)
