from django.db import migrations


def seed_hm_design(apps, schema_editor):
    Company = apps.get_model('website', 'Company')
    Company.objects.update_or_create(
        slug='hm-design',
        defaults={
            'name': 'HM Design',
            'description': 'Professional photoshoot services.',
            'about': 'Photoshoot',
            'location': 'Nairobi',
            'products_dealt': 'Photoshoot',
            'is_active': True,
        },
    )


def remove_hm_design(apps, schema_editor):
    Company = apps.get_model('website', 'Company')
    Company.objects.filter(slug='hm-design').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('website', '0008_company_about_company_location_company_products_dealt'),
    ]

    operations = [
        migrations.RunPython(seed_hm_design, remove_hm_design),
    ]
