from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('students', '0003_alter_student_joining_date'),
    ]

    operations = [
        migrations.AlterField(
            model_name='student',
            name='joining_date',
            field=models.DateField(null=True, blank=True),
        ),
    ]
