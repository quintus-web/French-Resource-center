from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('resources', '0002_marc_lite_catalogue'),
    ]

    operations = [
        migrations.AlterField(
            model_name='resource',
            name='cover_image',
            field=models.URLField(blank=True, help_text='Paste a direct image URL for the cover'),
        ),
    ]
