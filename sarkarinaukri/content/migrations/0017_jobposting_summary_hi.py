from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('content', '0016_job_source_and_update'),
    ]

    operations = [
        migrations.AddField(
            model_name='jobposting',
            name='summary_hi',
            field=models.TextField(blank=True, help_text="Hindi summary, one point per line as 'लेबल: जानकारी'"),
        ),
    ]
