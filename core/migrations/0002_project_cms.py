from django.db import migrations, models
import django.db.models.deletion
from django.utils.text import slugify


def populate_project_slugs(apps, schema_editor):
    Project = apps.get_model("core", "Project")
    for project in Project.objects.all():
        base_slug = slugify(project.title)
        slug = base_slug
        suffix = 2
        while Project.objects.filter(slug=slug).exclude(pk=project.pk).exists():
            slug = f"{base_slug}-{suffix}"
            suffix += 1
        project.slug = slug
        project.save(update_fields=["slug"])


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="ProjectCategory",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100, unique=True, verbose_name="Nombre")),
                ("slug", models.SlugField(blank=True, max_length=120, unique=True)),
            ],
            options={
                "verbose_name": "Categoría de proyecto",
                "verbose_name_plural": "Categorías de proyectos",
                "ordering": ["name"],
            },
        ),
        migrations.AddField(
            model_name="project",
            name="slug",
            field=models.SlugField(blank=True, max_length=120, null=True),
        ),
        migrations.RunPython(populate_project_slugs, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="project",
            name="slug",
            field=models.SlugField(blank=True, max_length=120, unique=True),
        ),
        migrations.AddField(
            model_name="project",
            name="category",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="projects",
                to="core.projectcategory",
                verbose_name="Categoría",
            ),
        ),
        migrations.AddField(
            model_name="project",
            name="status",
            field=models.CharField(
                choices=[("draft", "Borrador"), ("published", "Publicado")],
                default="draft",
                max_length=10,
                verbose_name="Estado",
            ),
        ),
        migrations.AddField(
            model_name="project",
            name="featured",
            field=models.BooleanField(default=False, verbose_name="Destacado"),
        ),
        migrations.AddField(
            model_name="project",
            name="published_at",
            field=models.DateTimeField(blank=True, null=True, verbose_name="Fecha de publicación"),
        ),
    ]
