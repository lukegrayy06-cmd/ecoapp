from django.shortcuts import render, redirect
from .models import Contact

# Create your views here.
def index(request):
    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def services(request):
    return render(request, 'services.html')
def contact(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname', '')
        email = request.POST.get('email', '')
        message = request.POST.get('message', '')

        if fullname and email and message:
            Contact.objects.create(fullname=fullname, email=email, message=message)
            return redirect("index")

    return render(request, 'contact.html')
