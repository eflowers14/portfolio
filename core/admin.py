from django.contrib import admin

from .models import Profile, Skill, Project, ProjectCategory, SocialLink

# ============================================================
# Panel de administración de Django
# ============================================================
# Registrar un modelo aquí hace que aparezca en /admin/ y puedas
# crear/editar/borrar registros desde el navegador.
# ============================================================


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    # Campos que se muestran en la lista de perfiles
    list_display = ("name", "title", "email")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category")
    # Filtros laterales por categoría
    list_filter = ("category",)
    # Ordena por categoría y luego por nombre
    ordering = ("category", "name")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "status", "featured", "order", "url_demo")
    list_filter = ("status", "featured", "category")
    search_fields = ("title", "description", "technologies")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("published_at",)
    fieldsets = (
        ("Contenido", {
            "fields": ("title", "slug", "description", "category", "image")
        }),
        ("Publicación", {
            "fields": ("status", "featured", "published_at", "order")
        }),
        ("Enlaces y tecnologías", {
            "fields": ("technologies", "url_github", "url_demo")
        }),
    )
    list_editable = ("status", "featured", "order")
    ordering = ("order",)


@admin.register(ProjectCategory)
class ProjectCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    # Habilita la reordenación arrastrando en la lista


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ("label", "url", "icon")
