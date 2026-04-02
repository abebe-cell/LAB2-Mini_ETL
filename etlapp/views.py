from django.shortcuts import render, redirect
from .etl import run_etl

def upload_and_run(request):
    if request.method == "POST":
        file = request.FILES['csvfile']
        
        # I-save ang file as "students.csv"
        with open("students.csv", "wb+") as f:
            for chunk in file.chunks():
                f.write(chunk)
        
        # Daganon ang ETL process
        run_etl()
        return render(request, "upload.html", {"message": "ETL Process Successful!"})

    return render(request, "upload.html")