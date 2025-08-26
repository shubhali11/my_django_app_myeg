from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, Render! My Django app is running ")
