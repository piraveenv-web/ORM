from django.db import migrations, models

def add_sample_registrations(apps, schema_editor):
    Registration = apps.get_model("courses", "CourseRegistration")
    rows = [
        ("Arun Kumar", "arun@example.com", "CSE", "Python Programming", "2026-06-01", 1),
        ("Priya S", "priya@example.com", "IT", "Web Development", "2026-06-02", 1),
        ("Karthik R", "karthik@example.com", "ECE", "Data Structures", "2026-06-03", 2),
        ("Divya M", "divya@example.com", "CSE", "Database Management", "2026-06-04", 2),
        ("Rahul P", "rahul@example.com", "EEE", "Computer Networks", "2026-06-05", 3),
        ("Nisha K", "nisha@example.com", "IT", "Java Programming", "2026-06-06", 1),
        ("Vijay A", "vijay@example.com", "MECH", "Python Programming", "2026-06-07", 2),
        ("Meena T", "meena@example.com", "CSE", "Web Development", "2026-06-08", 3),
        ("Santhosh B", "santhosh@example.com", "ECE", "Database Management", "2026-06-09", 4),
        ("Anitha R", "anitha@example.com", "IT", "Data Structures", "2026-06-10", 2),
    ]
    for name, email, dept, course, date, semester in rows:
        Registration.objects.get_or_create(
            email=email,
            defaults={"student_name": name, "department": dept, "course_name": course,
                      "registration_date": date, "semester": semester},
        )

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="CourseRegistration",
            fields=[
                ("registration_id", models.AutoField(primary_key=True, serialize=False)),
                ("student_name", models.CharField(max_length=100)),
                ("email", models.EmailField(max_length=254, unique=True)),
                ("department", models.CharField(max_length=100)),
                ("course_name", models.CharField(max_length=100)),
                ("registration_date", models.DateField()),
                ("semester", models.PositiveSmallIntegerField()),
            ],
            options={"db_table": "course_registrations", "ordering": ["registration_id"]},
        ),
        migrations.RunPython(add_sample_registrations, migrations.RunPython.noop),
    ]
