import csv
from .models import CleanStudent

def run_etl():
    # 1. EXTRACT: Ablihan ang gi-upload nga file
    with open("students.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # 2. TRANSFORM: Limpyohan ang data (Mapping)
            # Kung walay name, "Unknown" ang ibutang. Kung walay course, "N/A".
            s_id = row['id']
            s_name = row['name'] if row['name'] else "Unknown"
            s_course = row['course'] if row['course'] else "N/A"

            # 3. LOAD: I-save sa atong CleanStudent table
            CleanStudent.objects.create(
                student_id=s_id,
                name=s_name,
                course=s_course
            )