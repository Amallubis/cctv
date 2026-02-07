from django.shortcuts import render


# Create your views here.
def home(request):
    cameras = [
        {"id": "cam1", "name": "Kamera 1"},
        {"id": "cam2", "name": "Kamera 2"},
        {"id": "cam3", "name": "Kamera 3"},
        {"id": "cam4", "name": "Kamera 4"},
    ]

    return render(request, "cctv/home.html", {"cameras": cameras})
