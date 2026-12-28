"""
Comando de gestión: python manage.py seed

Rellena la base de datos con el contenido del portfolio.
Puede ejecutarse todas las veces que quieras: usa update_or_create,
así que NO crea registros duplicados (si el registro ya existe,
solo lo actualiza).
"""
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from django.utils import timezone

from core.models import Profile, Skill, Project, ProjectCategory, SocialLink

# ------------------------------------------------------------
# CONTENIDO
# ------------------------------------------------------------
# Definimos todos los datos en estas listas/diccionarios para que
# sea fácil editarlos y re-ejecutar el seed.
# ------------------------------------------------------------

PROFILE_DATA = {
    "name": "Enrique Alejandro Flores Marín",
    "title": "Ingeniero Informático",
    "summary": (
        "Ingeniero informático entusiasmado con el software, el hardware, "
        "el desarrollo y el manejo de datos. Apasionado por la transparencia "
        "y la protección de los datos. Amante de opencode y con ganas de "
        "contribuir a la sociedad."
    ),
    "email": "enriquealejandrofloresmarin@gmail.com",
}

# Cada categoría es un diccionario: {"categoría": ["habilidad1", ...]}
SKILLS_DATA = [
    {"category": "Lenguajes", "items": ["Python", "JavaScript", "TypeScript", "C", "Java"]},
    {"category": "Frameworks", "items": ["Django", "React"]},
    {"category": "Bases de datos", "items": ["PostgreSQL", "SQLite"]},
    {"category": "Herramientas", "items": ["Docker", "Vite", "Tailwind", "Supabase", "Git"]},
]

# Imágenes de los proyectos.
# Viven COMMITEADAS en el repo en media/projects/ (por eso también
# existen en Render, cuyo disco es efímero). El seed solo enlaza la
# ruta en la base de datos. Para cambiar una imagen, reemplaza el
# archivo en media/projects/ y haz commit.
PROJECT_IMAGES = {
    "Comida Clara": "projects/comida-clara.png",
    "Mayte Canvas": "projects/mayte-canvas.png",
    "Remesas Express": "projects/remesas-express.png",
    "Cirugía Segura": "projects/cirugia-segura.webp",
}

# order -> menor número, aparece primero
PROJECTS_DATA = [
    {
        "title": "Comida Clara",
        "category": "Aplicaciones web",
        "featured": True,
        "description": (
            "Web que permite indicar los ingredientes que tienes en casa y te da "
            "una lista de los platos posibles, ordenados por la menor cantidad "
            "de ingredientes a usar."
        ),
        "technologies": "TypeScript, JavaScript, CSS, TanStack, Vite, Vercel",
        "url_github": "https://github.com/eflowers14/comidaclara",
        "url_demo": "https://comidaclara.vercel.app/",
        "order": 1,
    },
    {
        "title": "Mayte Canvas",
        "category": "Aplicaciones web",
        "featured": False,
        "description": (
            "Web collage de las pinturas hechas por mi tía. Fue mi primera web "
            "pagada, por eso le tengo cariño, además recibo dinero por cada "
            "pintura vendida."
        ),
        "technologies": "TypeScript, JavaScript, CSS, Tailwind, Vercel",
        "url_github": "https://github.com/eflowers14/mayteCanvas",
        "url_demo": "https://mayte-canvas.vercel.app/",
        "order": 2,
    },
    {
        "title": "Remesas Express",
        "category": "Fintech",
        "featured": True,
        "description": (
            "Web para mostrar los precios actuales de mis remesas. Los clientes "
            "entran directamente, ven cuánto dinero ganarían y las cuentas a "
            "las que depositar."
        ),
        "technologies": "TypeScript, JavaScript, CSS, TanStack, Vite, PostgreSQL, Supabase, Vercel",
        "url_github": "https://github.com/eflowers14/remesas-express",
        "url_demo": "https://remesasexpress.vercel.app/",
        "order": 3,
    },
    {
        "title": "Cirugía Segura",
        "category": "Aplicaciones web",
        "featured": True,
        "description": (
            "Sitio informativo y catálogo de procedimientos quirúrgicos para "
            "ayudar a pacientes a conocer sus opciones y preparar consultas "
            "con su equipo de salud."
        ),
        "technologies": "Next.js, React, TypeScript, Tailwind CSS, Supabase",
        "url_github": "https://github.com/eflowers14/cirugia-segura",
        "url_demo": "https://cirugia-segura-flores.vercel.app/",
        "order": 4,
    },
]

SOCIAL_LINKS_DATA = [
    {"label": "GitHub", "url": "https://github.com/eflowers14", "icon": "github"},
    {
        # NOTA: no pude verificar este enlace (LinkedIn bloquea búsquedas).
        # Revisa tu perfil y actualiza la URL aquí si no es la correcta.
        "label": "LinkedIn",
        "url": "https://www.linkedin.com/in/enrique-alejandro-flores-marin/",
        "icon": "linkedin",
    },
    {"label": "Twitter/X", "url": "https://x.com/eflowersssss", "icon": "twitter"},
    {"label": "YouTube", "url": "https://www.youtube.com/@eflowersssss", "icon": "youtube"},
]


class Command(BaseCommand):
    help = "Rellena la base de datos con el contenido del portfolio (re-ejecutable)."

    def handle(self, *args, **options):
        # self.stdout es la forma correcta de imprimir mensajes en un comando
        self.stdout.write("Cargando datos...")

        # Limpiamos los datos previos para que el seed sea determinista:
        # así no quedan registros viejos ni duplicados al volver a ejecutarlo.
        Profile.objects.all().delete()
        Skill.objects.all().delete()
        Project.objects.all().delete()
        ProjectCategory.objects.all().delete()
        SocialLink.objects.all().delete()

        # 1) Perfil: get_or_create por email (clave única)
        profile, created = Profile.objects.get_or_create(
            email=PROFILE_DATA["email"], defaults=PROFILE_DATA
        )
        # Si ya existía, lo actualizamos con los datos nuevos
        for field, value in PROFILE_DATA.items():
            setattr(profile, field, value)
        profile.save()
        self.stdout.write(self.style.SUCCESS(f"  Perfil listo: {profile.name}"))

        # 2) Habilidades: update_or_create por (nombre, categoría)
        for skill_data in SKILLS_DATA:
            for skill_name in skill_data["items"]:
                skill, created = Skill.objects.update_or_create(
                    name=skill_name,
                    category=skill_data["category"],
                )
        self.stdout.write(self.style.SUCCESS("  Habilidades listas"))

        # 3) Proyectos: update_or_create por 'title' para no duplicar.
        #    La imagen se enlaza desde media/projects/ (commiteada en el repo).
        for project_data in PROJECTS_DATA:
            category, _ = ProjectCategory.objects.get_or_create(
                name=project_data["category"]
            )
            project, created = Project.objects.update_or_create(
                title=project_data["title"],
                defaults={
                    "description": project_data["description"],
                    "technologies": project_data["technologies"],
                    "url_github": project_data["url_github"],
                    "url_demo": project_data["url_demo"],
                    "order": project_data["order"],
                    "category": category,
                    "status": Project.Status.PUBLISHED,
                    "featured": project_data["featured"],
                    "published_at": timezone.now(),
                },
            )

            # Enlazamos la imagen si el archivo existe en el repo.
            image_rel = PROJECT_IMAGES[project_data["title"]]
            if (settings.MEDIA_ROOT / image_rel).exists():
                project.image = image_rel
                project.save()

        self.stdout.write(self.style.SUCCESS("  Proyectos listos"))

        # 4) Redes sociales: update_or_create por url
        for social_data in SOCIAL_LINKS_DATA:
            link, created = SocialLink.objects.update_or_create(
                url=social_data["url"],
                defaults={"label": social_data["label"], "icon": social_data["icon"]},
            )
        self.stdout.write(self.style.SUCCESS("  Enlaces sociales listos"))

        self.stdout.write(
            self.style.SUCCESS("Seed completado. ¡Todo el contenido está cargado!")
        )
