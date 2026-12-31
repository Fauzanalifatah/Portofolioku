from django.db import migrations


def seed_initial_content(apps, schema_editor):
    db = schema_editor.connection.alias

    SiteProfile = apps.get_model("assets", "SiteProfile")
    if not SiteProfile.objects.using(db).exists():
        SiteProfile.objects.using(db).create(pk=1)

    HeroHighlight = apps.get_model("assets", "HeroHighlight")
    if not HeroHighlight.objects.using(db).exists():
        HeroHighlight.objects.using(db).bulk_create(
            [
                HeroHighlight(
                    title="Web Development",
                    subtitle="Membangun solusi digital",
                    icon_class="fas fa-code",
                    target_section="#skills-education",
                    position=1,
                ),
                HeroHighlight(
                    title="Data Analytics",
                    subtitle="Mengolah data menjadi insight",
                    icon_class="fas fa-chart-bar",
                    target_section="#skills-education",
                    position=2,
                ),
                HeroHighlight(
                    title="GIS for Business",
                    subtitle="Analisis spasial untuk bisnis",
                    icon_class="fas fa-layer-group",
                    target_section="#portfolio",
                    position=3,
                ),
                HeroHighlight(
                    title="Digital Marketing",
                    subtitle="Mengembangkan brand secara digital",
                    icon_class="fas fa-bullhorn",
                    target_section="#portfolio",
                    position=4,
                ),
            ]
        )

    SkillItem = apps.get_model("assets", "SkillItem")
    if not SkillItem.objects.using(db).exists():
        SkillItem.objects.using(db).bulk_create(
            [
                SkillItem(name="HTML", kind="core", icon_class="fab fa-html5", icon_color="#e34c26", position=1),
                SkillItem(name="CSS", kind="core", icon_class="fab fa-css3-alt", icon_color="#264de4", position=2),
                SkillItem(name="JavaScript", kind="core", icon_class="fab fa-js-square", icon_color="#e6b800", position=3),
                SkillItem(name="Figma", kind="core", icon_class="fab fa-figma", icon_color="#a259ff", position=4),
                SkillItem(name="Data Analytics", kind="tag", icon_class="fas fa-chart-line", icon_color="#E5A00D", position=1),
                SkillItem(name="GIS for Business", kind="tag", icon_class="fas fa-map-marked-alt", icon_color="#E5A00D", position=2),
                SkillItem(name="Digital Marketing", kind="tag", icon_class="fas fa-bullhorn", icon_color="#E5A00D", position=3),
            ]
        )

    EducationItem = apps.get_model("assets", "EducationItem")
    if not EducationItem.objects.using(db).exists():
        EducationItem.objects.using(db).bulk_create(
            [
                EducationItem(
                    period="2024 - Sekarang",
                    institution="Universitas Negeri Makassar",
                    program="S1 - Bisnis Digital",
                    fallback_logo_path="media/site/education/LOGO UNM.png",
                    position=1,
                ),
                EducationItem(
                    period="2021 - 2024",
                    institution="SMA Negeri 1 Buru",
                    program="Jurusan IPA",
                    fallback_logo_path="media/site/education/LOGO SMA 1.png",
                    position=2,
                ),
                EducationItem(
                    period="2018 - 2021",
                    institution="MTs AL-HILAAL NAMLEA",
                    program="",
                    fallback_logo_path="media/site/education/LOGO MTS.png",
                    position=3,
                ),
            ]
        )

    PortfolioItem = apps.get_model("assets", "PortfolioItem")
    if not PortfolioItem.objects.using(db).exists():
        PortfolioItem.objects.using(db).bulk_create(
            [
                PortfolioItem(
                    title="Desain Website Modern dengan UI/UX Design Terkini",
                    category="web",
                    badge="WEB DESIGN",
                    date_label="7 Mei 2025",
                    fallback_image_path="media/site/portfolio/Gambar 1.jpeg",
                    detail_content=(
                        '<p>Mahasiswa Program Studi Bisnis Digital, Fakultas Ekonomi dan Bisnis, '
                        'Universitas Negeri Makassar mengembangkan website modern dengan menggunakan '
                        'teknologi terkini dalam UI/UX Design.</p>'
                        '<p>Proyek ini dirancang dengan mengembangkan platform "Satu Jejak" yang '
                        'membahas tentang jual beli catatan dan bertujuan memajukan dunia teknologi '
                        'serta membuka peluang baru dalam bidang edukasi digital.</p>'
                        '<p>Keunggulan yang bisa didapat bukan hanya pengetahuan, melainkan juga '
                        'peluang penghasilan tambahan bagi mahasiswa.</p>'
                    ),
                    position=1,
                ),
                PortfolioItem(
                    title='UAS Digital Marketing Days, Best Social Media "PureLyfe"',
                    category="penghargaan",
                    badge="PENGHARGAAN",
                    date_label="7 Desember 2025",
                    fallback_image_path="media/site/portfolio/Gambar 2.jpeg",
                    detail_content=(
                        '<p>Kami meraih penghargaan sebagai "Best Social Media" dalam rangka UAS '
                        'Digital Marketing Days melalui akun Instagram @PureLyfe bersama anggota tim: '
                        'Muhammad Fauzan Ali Fatah, Andi Syarafina Muslim, &amp; Nurul Azizah '
                        'Syahputri Sudirman.</p>'
                        '<div style="margin: 1.5rem 0; text-align: center;">'
                        '<img src="media/site/articles/Gambar 1 (2).jpeg" alt="Digital Marketing Event" '
                        'style="width: 65%; max-width: 100%; border-radius: 14px;">'
                        '</div>'
                        '<p>Produk yang dipresentasikan adalah Edible Cup, inovasi kemasan gelas ramah '
                        'lingkungan yang dapat dimakan untuk menggantikan gelas plastik sekali pakai.</p>'
                        '<div style="margin: 1.5rem 0; text-align: center;">'
                        '<img src="media/site/articles/Gambar 2 (2).jpeg" alt="Team Presentation" '
                        'style="width: 65%; max-width: 100%; border-radius: 14px;">'
                        '</div>'
                        '<p>Selain itu terdapat pula tim rekan yang menjuarai ajang Digital Marketing '
                        'Days lewat platform jasa "KaryaGuna".</p>'
                    ),
                    position=2,
                ),
                PortfolioItem(
                    title="Team Tigital Raih Penghargaan Best Video 2 di National Business Plan Competition 2025 FISH-H",
                    category="penghargaan",
                    badge="PENGHARGAAN",
                    date_label="7-9 Mei 2025",
                    fallback_image_path="media/site/portfolio/Gambar 3 (Tampilan Awal).png",
                    detail_content=(
                        '<p>Tim mahasiswa Program Studi Bisnis Digital FEB Universitas Negeri Makassar '
                        '(Andi Sifa Ramadani, Miskatul Jannah, dan Muhammad Fauzan Ali Fatah) meraih '
                        'penghargaan Best Video 2 pada ajang National Business Plan Competition '
                        'Business Project 5.0.</p>'
                        '<div style="margin: 1.5rem 0; text-align: center;">'
                        '<img src="media/site/portfolio/Gambar 3 (Dalam).jpeg" alt="Team Tigital" '
                        'style="width: 75%; max-width: 100%; border-radius: 14px;">'
                        '</div>'
                        '<p>Kompetisi ini diselenggarakan oleh HIMANIS FIS-H UNM pada 7–9 Mei 2025 '
                        'sebagai wadah mahasiswa seluruh Indonesia mengembangkan ide bisnis inovatif.</p>'
                        '<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin: 1.5rem 0;">'
                        '<img src="media/site/portfolio/Gambar 3 (Dalam 1).jpeg" alt="Presentasi 1" '
                        'style="width: 100%; height: 100%; object-fit: cover; border-radius: 12px;">'
                        '<div style="display: flex; flex-direction: column; gap: 1rem;">'
                        '<img src="media/site/portfolio/Gambar 3 (Dalam 3).jpeg" alt="Presentasi 2" '
                        'style="width: 100%; object-fit: cover; border-radius: 12px;">'
                        '<img src="media/site/portfolio/Gambar 3 (Dalam 4).jpeg" alt="Presentasi 3" '
                        'style="width: 100%; object-fit: cover; border-radius: 12px;">'
                        '</div>'
                        '</div>'
                        '<div style="margin: 1.5rem 0; text-align: center;">'
                        '<img src="media/site/portfolio/Gambar 3 (Dalam 2).jpeg" alt="Delegasi UNM" '
                        'style="width: 65%; max-width: 100%; border-radius: 14px;">'
                        '</div>'
                    ),
                    position=3,
                ),
            ]
        )

    BlogPost = apps.get_model("assets", "BlogPost")
    if not BlogPost.objects.using(db).exists():
        BlogPost.objects.using(db).bulk_create(
            [
                BlogPost(
                    title="MENGAPA TEKNIK SCAMPER ITU PENTING? BAGAIMANA CARA MENGAPLIKASIKAN TEKNIK SCAMPER INI?",
                    excerpt=(
                        "Apa Itu Teknik Scamper? Kalian perlu tau bahwa jika ingin membangun sebuah "
                        "ide bisnis maka itu harus tau dulu metode-metode yang ingin kita terapkan "
                        "ke dunia bisnis. nah teman-teman bisnis itu tidak segampang yang kalian "
                        "pikir, oh bisnis........"
                    ),
                    published_label="20 September 2025",
                    external_url="https://fauzanalifatah.blogspot.com/2025/09/teknik-scamper-dan-mengaplikasikan.html",
                    fallback_image_path="media/site/blog/Gambar 1.png",
                    position=1,
                ),
                BlogPost(
                    title="GAK COBA MAKA......",
                    excerpt=(
                        "Kalian pernah kah mencoba sesuatu yang baru dan merasa takut gagal? Jangan "
                        "biarkan ketakutan itu menghalangi langkahmu untuk meraih impian. Setiap "
                        "kegagalan adalah pelajaran berharga yang membawa kita lebih dekat ke kesuksesan....."
                    ),
                    published_label="27 September 2025",
                    external_url="https://fauzanalifatah.blogspot.com/2025/09/gak-coba-maka.html",
                    fallback_image_path="media/site/blog/Gambar 2.jpg",
                    position=2,
                ),
            ]
        )


class Migration(migrations.Migration):
    dependencies = [
        ("assets", "0003_blogpost_educationitem_herohighlight_portfolioitem_and_more"),
    ]

    operations = [
        migrations.RunPython(seed_initial_content, migrations.RunPython.noop),
    ]
