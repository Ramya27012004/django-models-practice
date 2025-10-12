from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from app.models import *
from django.db.models.functions import Length
def insert_Topic(request):
    tn=input('enter the topic_name')
    TO=Topic.objects.get_or_create(topic_name=tn)
    if TO[1]:
       QLTO=Topic.objects.all()
       d={'QLTO':QLTO}
       return render(request,'display_topic.html',d)
    else:
        return HttpResponse('Topic is already exit')


# def insert_Webpage(request):
#     tn=input('enter the topic_name')
#     TO=Topic.objects.get(topic_name=tn)
#     na=input('enter the name')
#     ul=input('enter the url')
#     TWO=Webpage.objects.get_or_create(topic_name=TO,name=na,url=ul)
#     if TWO[1]:
#         return HttpResponse('Webpage is created')
#     else:
#         return HttpResponse('Webpage is alredy exit')
    
def insert_Webpage(request):
    tn=input('enter the topic_name')
    TO=Topic.objects.filter(topic_name=tn)
    if TO:
        TO=TO[0]
        na=input('enter the name')
        ul=input('enter the url')
        TWO=Webpage.objects.get_or_create(topic_name=TO,name=na,url=ul)
        if TWO[1]:
            QLWO=Webpage.objects.all()
            d={'QLWO':QLWO}
            return render(request,'display_webpage.html',d)
        else:
            return HttpResponse('Webpage is alredy exit')
    else:
        return HttpResponse('Topic is not exit')
    
def insert_Acessrecord(request):
    wid=int(input('enter the id'))
    WO=Webpage.objects.get(pk=wid)
    author=input('enter the author')
    date=input('enter the date')
    TARO=AccessRecord.objects.get_or_create(name=WO,author=author,date=date)
    if TARO[1]:
        return HttpResponse('Accessrecord is created')
    else:
        return HttpResponse('Accessrecord is not created')
def display_topic(request):
    QLTO=Topic.objects.all()
    d={'QLTO':QLTO}
    return render(request,'display_topic.html',d)
def display_webpage(request):
    QLWO=Webpage.objects.all()
    QLWO=Webpage.objects.all()[::-1]
    QLWO=Webpage.objects.all()[:2:]
    QLWO=Webpage.objects.all().order_by('name')
    QLWO=Webpage.objects.all().order_by('-name')
    QLWO=Webpage.objects.exclude(topic_name='Cricket')
    QLWO=Webpage.objects.all().order_by(Length('name'))
    QLWO=Webpage.objects.all().order_by(Length('name').desc())

    d={'QLWO':QLWO}
    return render(request,'display_webpage.html',d)
