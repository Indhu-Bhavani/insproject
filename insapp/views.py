from django.shortcuts import render
from . models import feedbackdata
from . models import CourseData

# Create your views here.
def home(request):
    return render(request,'insapp/home.html')

def about(request):
    return render(request,'insapp/about.html')

def contact(request):
    return render(request,'insapp/contact.html')

def feedback(request):
    if request.method == 'GET':
        return render(request,'insapp/feedback.html')
    else:
        feedbackdata(
            name = request.POST.get('fname'),
            rating = request.POST.get('frating'),
            comment = request.POST.get('fcomment')
        ).save()
        fd = feedbackdata.objects.all()
        return render(request, 'insapp/feedback.html', {'fd':fd})

def services(request):
    cd = CourseData.objects.all()
    return render(request,'insapp/services.html', {'cd':cd})

def gallery(request):
    return render(request,'insapp/gallery.html')



