from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('content', '0017_jobposting_summary_hi'),
    ]

    operations = [
        migrations.AddField(
            model_name='examresult',
            name='summary_hi',
            field=models.TextField(blank=True, help_text="Hindi summary, one point per line as 'लेबल: जानकारी'"),
        ),
    ]
